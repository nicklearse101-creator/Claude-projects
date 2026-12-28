-- Crash damage for the Nova GTE. Goes by how much speed the car really loses in a hit, where it was struck and which way it was pushed.
-- under 10 mph: scuffs only (the game's own scratches)   10-20: shallow dent   20-30: crumpled, lamp gone   30-45: folded, bonnet buckled, bumper loose   45+: bumper hanging
local PARTS = require('damage_parts')          -- every mesh that can bend: name, where its node sits, and the box it fills (made by build.py)
local DEBUG = false
local TEST = nil                                 -- TESTHITS (only the build tests fill this in)

local MPH = 2.2369
local DEPTH = { { 10, 0.012 }, { 15, 0.040 }, { 20, 0.085 }, { 30, 0.19 }, { 45, 0.29 }, { 60, 0.34 } }      -- mph lost in the hit -> metres pushed in
local hits, queue, event, undamaged = {}, {}, nil, 0
local prev = vec3()
local root = ac.findNodes('carRoot:' .. car.index)
local sin, abs, max, min, sqrt = math.sin, math.abs, math.max, math.min, math.sqrt

local function lerpTable(t, x)
  if x <= t[1][1] then return x < t[1][1] and 0 or t[1][2] end
  for i = 2, #t do
    if x <= t[i][1] then local a, b = t[i - 1], t[i]; return a[2] + (b[2] - a[2]) * (x - a[1]) / (b[1] - a[1]) end
  end
  return t[#t][2]
end
local function sat(x) return x < 0 and 0 or (x > 1 and 1 or x) end

local nodes = {}
local function node(n) if not nodes[n] then nodes[n] = root:findNodes(n) end return nodes[n] end
local function show(n, v) local r = root:findNodes(n):findMeshes('?'); if r and #r > 0 then r:setVisible(v) end end

-- sheet steel folds along sharp, uneven creases with flat areas between them: a zigzag whose lines wander, never a regular wave
local function zig(u)                                             -- the tips are rounded a little: steel has a bend radius
  u = u - math.floor(u); local t = u < 0.5 and 4 * u - 1 or 3 - 4 * u; return t * (1.28 - 0.28 * t * t)
end
local function crease(h, x, y, z)
  local u = x * h.a1 + y * h.b1 + z * h.c1 + 0.35 * sin(y * 5.1 + z * 3.7 + h.s) + 0.25 * sin(x * 4.3 - y * 2.9 + h.s * 2)
  local w = x * h.a2 + y * h.b2 + z * h.c2 + 0.45 * sin(x * 3.3 + z * 4.9 + h.s * 3)
  local big, small = zig(u), zig(w)
  local patch = 0.5 + 0.5 * sin(x * 6.1 + y * 7.7 + z * 5.3 + h.s * 5)          -- some areas fold a lot, others hardly
  return big * (0.35 + 0.65 * patch), small * patch * patch
end
-- how far one hit moves the point x, y, z (car space: x left, y up, z forward). crumple: 1 steel, about 0.3 plastic bumper, 0 number plate
local function push(h, x, y, z, crumple)
  local rx, ry, rz = x - h.x, y - h.y, z - h.z
  local a = rx * h.dx + rz * h.dz                                -- how deep behind the struck face
  if a >= h.L then return 0, 0, 0 end
  local s = rx * h.dz - rz * h.dx                                -- sideways from the middle of the contact
  s = abs(s) - h.W; if s < 0 then s = 0 end
  local q = (s * s + ry * ry * 0.45) / h.R2
  if q >= 1 then return 0, 0, 0 end
  local w = (1 - q); w = w * w
  local k = 1
  if a > 0 then local t = a / h.L; k = (1 - t) * (1 - t) * (1 + 2 * t) end
  if h.zone == 1 then k = k * sat((z - 0.40) / 0.45) elseif h.zone == 2 then k = k * sat((-z - 0.95) / 0.35) end    -- the cabin stays whole
  local m = h.depth * w * k
  if m < 1e-5 then return 0, 0, 0 end
  if crumple == 0 then return h.dx * m, -0.05 * m, h.dz * m end
  local big, small = crease(h, x, y, z)
  if h.zone >= 3 then crumple = crumple * 0.55; small = 0 end       -- a door is one big thin sheet: a deep bowl with a few long creases
  local fold = min(m, 0.16) * crumple * (0.75 + 0.5 * k * (1 - k) * 4)       -- most folding is part way back, where the metal gives
  local f = m + fold * (0.30 * big + 0.09 * small)
  local lift = fold * (0.17 * big - 0.05 * small) - 0.05 * m
  local side = fold * 0.08 * small
  return h.dx * f + h.dz * side, lift, h.dz * f - h.dx * side
end
local function bend(x, y, z, up, crumple)
  local dx, dy, dz = 0, 0, 0
  for i = 1, #hits do
    local a, b, c = push(hits[i], x, y, z, crumple or 1); dx, dy, dz = dx + a, dy + b, dz + c
    if up then                                                   -- a bonnet pushed back folds upwards behind the struck edge
      local h = hits[i]
      if h.zone == 1 and h.mph > 18 then local t = (h.z - z - 0.38) / 0.30; dy = dy + min(0.13, h.depth * 0.55) * math.exp(-t * t) * sat(1.15 - abs(x - h.x) * 0.9) * sat((z - 0.75) / 0.12) end
    end
  end
  local l = sqrt(dx * dx + dy * dy + dz * dz)
  if l > 0.40 then local k = 0.40 / l; dx, dy, dz = dx * k, dy * k, dz * k end
  return dx, dy, dz
end

local function deform(p)
  if not p.ref then
    p.ref = root:findMeshes(p.n)
    if not p.ref or #p.ref == 0 then p.dead = true return 0 end
    if DEBUG then ac.log('NOVADMG reading ' .. p.n .. ' found ' .. #p.ref) end
    p.org = p.ref:getVertices()
    p.new = p.ref:getVertices()                                  -- a second copy to write into (cloning the first one fails)
    if not p.org or not p.new then p.dead = true return 0 end
  end
  local new, was = p.new, p.bent
  local n, o, v = p.org:size(), p.org.raw, new.raw
  if DEBUG then ac.log('NOVADMG bending ' .. p.n .. ' points ' .. n) end
  local X, Y, Z, up, e, cr = p.x, p.y, p.z, p.up, 0.014, p.k or 1
  for i = 0, n - 1 do
    local P, N = o[i].pos, o[i].normal
    local x, y, z = P.x + X, P.y + Y, P.z + Z
    local dx, dy, dz = bend(x, y, z, up, cr)
    if dx ~= 0 or dy ~= 0 or dz ~= 0 then
      v[i].pos.x, v[i].pos.y, v[i].pos.z = P.x + dx, P.y + dy, P.z + dz
      -- shading: bend two directions lying in the surface and take the new square-on direction
      local nx, ny, nz = N.x, N.y, N.z
      local tx, ty, tz
      if abs(ny) < 0.9 then tx, ty, tz = nz, 0, -nx else tx, ty, tz = 0, -nz, ny end
      local l = 1 / sqrt(tx * tx + ty * ty + tz * tz); tx, ty, tz = tx * l, ty * l, tz * l
      local bx, by, bz = ny * tz - nz * ty, nz * tx - nx * tz, nx * ty - ny * tx
      local ax, ay, az = bend(x + tx * e, y + ty * e, z + tz * e, up, cr)
      local cx, cy, cz = bend(x + bx * e, y + by * e, z + bz * e, up, cr)
      local ux, uy, uz = tx * e + ax - dx, ty * e + ay - dy, tz * e + az - dz
      local wx, wy, wz = bx * e + cx - dx, by * e + cy - dy, bz * e + cz - dz
      local mx, my, mz = uy * wz - uz * wy, uz * wx - ux * wz, ux * wy - uy * wx
      l = sqrt(mx * mx + my * my + mz * mz)
      if l > 1e-12 then
        if mx * nx + my * ny + mz * nz < 0 then l = -l end
        v[i].normal.x, v[i].normal.y, v[i].normal.z = mx / l, my / l, mz / l
      end
    elseif was then
      v[i].pos.x, v[i].pos.y, v[i].pos.z = P.x, P.y, P.z; v[i].normal.x, v[i].normal.y, v[i].normal.z = N.x, N.y, N.z
    end
  end
  if DEBUG then ac.log('NOVADMG writing') end
  p.ref:alterVertices(new); p.bent = true
  return n
end

-- things that break or come loose
local LAMPS = { FL = vec3(0.54, 0.64, 1.68), FR = vec3(-0.54, 0.64, 1.68), RL = vec3(0.64, 0.70, -1.67), RR = vec3(-0.64, 0.70, -1.67) }
local PANES = {
  { 'DOOR_L_Glass_side', 'INT_DOOR_L_Glass_side_in', 'SHARD_DL', vec3(0.62, 1.06, 0.02) }, { 'DOOR_R_Glass_side', 'INT_DOOR_R_Glass_side_in', 'SHARD_DR', vec3(-0.62, 1.06, 0.02) },
  { 'QGLASS_L_Glass_side', 'QGLASS_L_Glass_side_in', 'SHARD_QL', vec3(0.61, 1.06, -0.97) }, { 'QGLASS_R_Glass_side', 'QGLASS_R_Glass_side_in', 'SHARD_QR', vec3(-0.61, 1.06, -0.97) },
  { 'TAILGATE_Glass_side', 'TAILGATE_Glass_side_in', 'SHARD_T', vec3(0, 1.10, -1.44) } }
local broken = {}
local loose = { front = { a = 0, v = 0, t = 0, s = 1 }, rear = { a = 0, v = 0, t = 0, s = 1 } }
local bonnet, tail, mirror = 0, 0, { L = 0, R = 0 }

local function breakThings(h)
  for k, p in pairs(LAMPS) do
    if not broken[k] and (h.zone == 1) == (k:sub(1, 1) == 'F') and h.zone ~= 0 then
      local dx, dy, dz = bend(p.x, p.y, p.z)
      if sqrt(dx * dx + dy * dy + dz * dz) > 0.045 or (h.mph > 14 and abs(p.x - h.x) < h.W + 0.17) then broken[k] = true; show('LAMP_' .. k, false); show('LAMPX_' .. k, true) end
    end
  end
  for i, g in ipairs(PANES) do
    if not broken[g[3]] then
      local go = false
      if i <= 4 then go = h.zone >= 3 and h.mph > 24 and g[4].x * h.x > 0 and abs(g[4].z - h.z) < 0.62 else go = h.zone == 2 and h.mph > 30 end
      if go then broken[g[3]] = true; root:findMeshes(g[1]):setVisible(false); root:findMeshes(g[2]):setVisible(false); show(g[3], true) end
    end
  end
  if (h.zone == 1 and h.mph > 42) or (h.zone >= 3 and h.mph > 45) then show('CRACK_ALL', true)
  elseif (h.zone == 1 and h.mph > 32) or (h.zone >= 3 and h.mph > 34) then show(h.x > 0 and 'CRACK_L' or 'CRACK_R', true) end
  if h.zone == 1 or h.zone == 2 then
    local b = h.zone == 1 and loose.front or loose.rear
    if h.mph > 30 then b.t = max(b.t, lerpTable({ { 30, 1.2 }, { 38, 2.6 }, { 45, 5.2 }, { 60, 6.6 } }, h.mph)); b.s = h.x > 0 and 1 or -1 end     -- degrees; the struck end drops
    if h.zone == 1 and h.mph > 26 then bonnet = max(bonnet, lerpTable({ { 26, 0.8 }, { 35, 2.2 }, { 50, 4.5 } }, h.mph)) end
    if h.zone == 2 and h.mph > 30 then tail = max(tail, lerpTable({ { 30, 0.8 }, { 45, 3 }, { 60, 5 } }, h.mph)) end
  elseif abs(h.z - 0.43) < 0.55 and h.mph > 14 then mirror[h.x > 0 and 'L' or 'R'] = min(62, 22 + h.mph) end
end

local REST = {}
local function turn(name, axis, deg, px, py, pz)                 -- turn a part about a point given in its own frame (every such node is square to the car)
  local n = node(name); if not n or #n == 0 then return end
  if not REST[name] then REST[name] = n:getPosition():clone() end
  local a = math.rad(deg); local c, s = math.cos(a), math.sin(a)
  local rx, ry, rz = px, py, pz                                    -- where that point would go if turned about the node itself
  if axis.z == 1 then rx, ry = px * c - py * s, px * s + py * c elseif axis.x == 1 then ry, rz = py * c - pz * s, py * s + pz * c else rx, rz = px * c + pz * s, -px * s + pz * c end
  n:setRotation(axis, a); local r = REST[name]; n:setPosition(vec3(r.x + px - rx, r.y + py - ry, r.z + pz - rz))
end
local function moveLoose(dt)
  local bump = car.acceleration.y - 1
  for k, b in pairs(loose) do
    if b.t > 0 then
      dt = min(dt, 0.03); b.v = b.v + ((b.t - b.a) * 260 - b.v * 9 - bump * b.t * 60) * dt; b.a = max(0, min(b.t * 1.12, b.a + b.v * dt)); if b.a <= 0 or b.a >= b.t * 1.12 then b.v = 0 end
      turn(k == 'front' and 'FRONT_BUMPER' or 'REAR_BUMPER', vec3(0, 0, 1), -b.a * b.s, -0.70 * b.s, 0, 0)
    end
  end
end

local function process(e)
  local dv = e.dv; dv.y = 0
  -- the struck spot: contacts furthest out on the side the push came from (later ones slide back along the car and say nothing about the hit)
  local l = max(1e-3, dv:length()); local ux, uz = dv.x / l, dv.z / l; local far = 9
  for _, p in ipairs(e.pts) do far = min(far, p.x * ux + p.z * uz) end
  local sx, sy, sz, n, lo, hi = 0, 0, 0, 0, 9, -9
  for i, p in ipairs(e.pts) do
    if p.x * ux + p.z * uz < far + 0.16 then local g = 1 / i; sx, sy, sz, n = sx + p.x * g, sy + p.y * g, sz + p.z * g, n + g; if i <= 6 then local s = p.x * uz - p.z * ux; lo, hi = min(lo, s), max(hi, s) end end
  end
  e.p, e.w = vec3(sx / n, sy / n, sz / n), max(0, hi - lo)
  local mph = dv:length() * MPH
  local was = math.sqrt(e.v0.x ^ 2 + e.v0.z ^ 2) * MPH; if was > 5 then mph = min(mph, max(was, mph * 0.6)) end      -- bouncing back adds speed change but no more crumpling
  if DEBUG then ac.log(string.format('NOVADMG hit %.1f mph at %.2f %.2f %.2f push %.2f %.2f speed before %.0f', mph, e.p.x, e.p.y, e.p.z, dv.x, dv.z, e.v0:length() * 3.6)) end
  if mph < 10 then return end
  dv:normalize()
  local h = { mph = mph, dx = dv.x, dz = dv.z, x = e.p.x, y = math.clamp(e.p.y, 0.42, 0.72), z = e.p.z, depth = lerpTable(DEPTH, mph), s = (e.p.x * 7.3 + e.p.z * 3.1 + mph) % 6.28 }
  local r1, r2 = h.s * 1.7, h.s * 2.9                              -- crease directions and spacing differ with every hit: about 20-30 cm, and finer ones 14-18 cm: broader than the panels' own points, or they turn blocky
  local k1, k2 = 3.7 + 0.7 * sin(r1), 6.4 + 0.9 * sin(r2)
  h.a1, h.b1, h.c1 = k1 * 0.75 * math.cos(r1), k1 * 0.55, k1 * 0.75 * sin(r1); h.a2, h.b2, h.c2 = k2 * 0.6 * sin(r2), k2 * 0.7, k2 * 0.6 * math.cos(r2)
  h.zone = abs(h.dz) > 0.6 and (h.dz < 0 and 1 or 2) or (h.x > 0 and 3 or 4)
  if (h.zone == 1 and h.z < 0.9) or (h.zone == 2 and h.z > -0.9) then h.zone = h.x > 0 and 3 or 4 end
  if h.zone >= 3 then h.depth = min(h.depth, 0.13) end
  h.W = min(0.60, e.w * 0.5 + 0.06); h.L = 0.30 + 2.2 * h.depth; h.R2 = (0.30 + 1.6 * h.depth) ^ 2
  hits[#hits + 1] = h; if #hits > 12 then table.remove(hits, 1) end
  local r = sqrt(h.R2) + h.W + 0.05
  for _, p in ipairs(PARTS) do                                   -- only what is near the hit
    if not p.dead and p.b[1] < h.x + r + h.L and p.b[4] > h.x - r - h.L and p.b[3] < h.z + r + h.L and p.b[6] > h.z - r - h.L and (not p.deep or h.depth > 0.10) and not p.queued then p.queued = true; queue[#queue + 1] = p end
  end
  if DEBUG then ac.log('NOVADMG queue ' .. #queue) end
  breakThings(h)
  if DEBUG then ac.log('NOVADMG broke things') end
  if DEBUG then ac.log('NOVADMG turning') end
  if bonnet > 0 then turn('MOTORHOOD', vec3(1, 0, 0), -bonnet, 0, 0, 0) end
  if tail > 0 then turn('REAR_HOOD', vec3(1, 0, 0), tail, 0, 0, 0) end
  for s, a in pairs(mirror) do if a > 0 then turn('DMIRROR_' .. s, vec3(0, 1, 0), s == 'L' and a or -a, 0, 0, 0) end end
end

local function repair()
  hits, queue = {}, {}
  for _, p in ipairs(PARTS) do p.queued = false; if p.bent then p.ref:alterVertices(p.org); p.bent = false end end
  for k in pairs(LAMPS) do show('LAMP_' .. k, true); show('LAMPX_' .. k, false) end
  for _, g in ipairs(PANES) do root:findMeshes(g[1]):setVisible(true); root:findMeshes(g[2]):setVisible(true); show(g[3], false) end
  show('CRACK_L', false); show('CRACK_R', false); show('CRACK_ALL', false)
  for n, r in pairs(REST) do node(n):setRotation(vec3(0, 1, 0), 0); node(n):setPosition(r) end
  broken, bonnet, tail, mirror = {}, 0, 0, { L = 0, R = 0 }
  for _, b in pairs(loose) do b.a, b.v, b.t = 0, 0, 0 end
  if DEBUG then ac.log('NOVADMG repaired') end
end

-- headlight beams: made here, one a side, so each goes out with its own lamp
local beams = {}
local function headlights()
  for k, x in pairs({ FL = 0.513, FR = -0.513 }) do
    local on = car.headlightsActive and not broken[k]
    if on and not beams[k] then
      local b = ac.LightSource(ac.LightType.Regular); b:linkTo(node('BODY'))
      b.position = vec3(x, 0.643, 1.80); b.direction = vec3(0, -0.10, 1):normalize(); b.color = rgb(12, 11, 9); b.range = 75; b.spot = 62; b.spotSharpness = 0.35; b.diffuseConcentration = 0.82; b.fadeAt = 350; b.fadeSmooth = 50; b.volumetricLight = true
      beams[k] = b
    elseif not on and beams[k] then beams[k]:dispose(); beams[k] = nil end
  end
end

local first = true
local function update(dt)
  if first then first = false; if DEBUG then ac.log('NOVADMG running, car ' .. car.index .. ' parts ' .. #PARTS) end end
  if TEST then
    TEST.t = (TEST.t or 0) + dt
    for _, q in ipairs(TEST) do if not q.done and TEST.t > q.t then q.done = true; process({ v0 = vec3(), dv = vec3(q.dx, 0, q.dz):scale(q.mph / MPH), pts = { vec3(q.x, q.y, q.z) } }) end end
    if #hits > 0 and TEST.t < TEST.mend then undamaged = 0 end
  end
  local v = car.localVelocity
  if car.collidedWith >= 0 then
    local c = car.collisionPosition
    if not event then event = { v0 = prev:clone(), dv = vec3(), best = 0, t = 0, quiet = 0, n = 0, pts = {} } end
    event.quiet = 0; event.n = event.n + 1; if event.n <= 24 then event.pts[event.n] = c:clone() end
    if DEBUG and event.n < 6 then ac.log(string.format('NOVADMG contact %.2f %.2f %.2f depth %.3f with %d v %.1f %.1f', c.x, c.y, c.z, car.collisionDepth, car.collidedWith, v.x, v.z)) end
  end
  if event then
    event.t, event.quiet = event.t + dt, event.quiet + dt
    local l = math.sqrt((v.x - event.v0.x) ^ 2 + (v.z - event.v0.z) ^ 2)
    if l > event.best then event.best = l; event.dv:set(v.x - event.v0.x, 0, v.z - event.v0.z) end
    if event.quiet > 0.06 or event.t > 0.22 then
      if #event.pts > 0 then process(event) end
      event = nil
    end
  end
  prev:set(v)
  local budget = 45000
  while #queue > 0 and budget > 0 do local p = table.remove(queue, 1); p.queued = false; budget = budget - max(500, deform(p)) end
  moveLoose(dt)
  headlights()
  -- the game clears its own damage after a repair or a reset: follow it
  if #hits > 0 then
    if car.damage[0] + car.damage[1] + car.damage[2] + car.damage[3] < 0.5 then undamaged = undamaged + dt else undamaged = 0 end
    if undamaged > 1 then undamaged = 0; repair() end
  end
end

local failed = false
function script.update(dt)
  if failed then return end
  local ok, err = pcall(update, dt)
  if not ok then failed = true; ac.log('Nova damage script stopped: ' .. tostring(err)) end      -- never let a fault here trouble the game
end
