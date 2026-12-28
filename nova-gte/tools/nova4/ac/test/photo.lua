local P = 'D:/ClaudeData/tmp/nova_ac/shots/'
local SH = dofile and nil
local shots = SHOTS_HERE
local i, t, state, cam, started, total = 0, 0, 'wait', nil, false, 0
local ctl = nil
local function log(s) ac.log('NOVAPHOTO '..s) end
local function place(s)
  local c = ac.getCar(0); local o, x, y, z = c.position, c.side, c.up, c.look
  local w = function(v) return o + x*(v[1]*SIDE_SIGN) + y*v[2] + z*v[3] end
  if s.cam == 'cockpit' then if cam then cam:dispose(); cam=nil end; ac.setCurrentCamera(ac.CameraMode.Cockpit); return end
  if not cam then cam = ac.grabCamera('nova photo') end
  local a, b = w(s.pos), w(s.at)
  cam.transform.position:set(a); cam.transform.look:set((b-a):normalize()); cam.transform.up:set(vec3(0,1,0)); cam.fov = s.fov or 40; cam.ownShare = 1
end
local TESTMODE = 'TMODE'
local tele
local function needle(n) local m = ac.findNodes('carRoot:0'):findNodes(n); local t = m:getTransformationRaw(); local a = math.deg(math.atan2(-t.up.x, t.side.x)); return a < -10 and a + 360 or a end
local D = nil   -- DRIVE test: standing start flat out, up through the gears, then full braking, then a gentle steady corner
local function drive(dt)
  local c = ac.getCar(0)
  if not D then D = {t=0, n=0, phase='go', marks={}, last=0, h=c.look:clone(), shift=0, x0=c.position:clone()}; log('DRIVE start') end
  D.t = D.t + dt; D.shift = math.max(0, D.shift - dt); local v = c.speedKmh; ctl.handbrake = 0; ctl.brake = 0; ctl.gas = 0; ctl.clutch = 1; ctl.gearUp = false; ctl.gearDown = false
  local off = (c.look.x*D.h.z - c.look.z*D.h.x)
  if D.phase == 'go' then
    if c.gear < 1 then ctl.gearUp = D.shift <= 0; if ctl.gearUp then D.shift = .4 end; D.t = 0; ctl.gas=.5
    else
      ctl.gas = D.shift > .15 and 0 or 1
      if c.gear == 1 and v < 12 then ctl.clutch = math.min(1, .25 + D.t*.9) end
      if c.rpm > 5950 and c.gear < 5 and D.shift <= 0 then ctl.gearUp = true; D.shift = .45 end
    end
    ctl.steer = math.max(-.2, math.min(.2, off*STEERK))
    for _, m in ipairs({48.28, 80.47, 96.56, 100, 128.7}) do if v >= m and not D.marks[m] then D.marks[m] = D.t; log(string.format('DRIVE 0-%.0f km/h (%.0f mph) in %.2f s, gear %d, speedo needle %.1f rpm %.0f needle %.1f', m, m/1.609, D.t, c.gear, needle('ARROW_SPEED'), c.rpm, needle('ARROW_RPM'))) end end
    if v >= 100 then D.phase = 'brake'; D.b = v; D.bt = D.t; tele('AT60MPH') end
  elseif D.phase == 'brake' then      -- flick left, wait, flick right, wait, the same off the throttle, then stop
    local q = D.t - D.bt; ctl.gas = q < 3.2 and (v < 97 and .8 or .3) or 0
    local p = q % 3.2; local st = p < .45 and .035 or (p > 1.6 and p < 2.05 and -.035 or 0); ctl.steer = q < 5.6 and st or math.max(-.2, math.min(.2, off*STEERK))
    if q < 5.6 then D.k = (D.k or 0) + 1; if D.k % 12 == 1 then log(string.format('DRIVE flick %.2f v %.1f steer %.3f yaw %.3f latG %.2f slip F %.1f %.1f R %.1f %.1f off %.3f', q, v, ctl.steer, c.localAngularVelocity.y, c.acceleration.x, c.wheels[0].slipAngle, c.wheels[1].slipAngle, c.wheels[2].slipAngle, c.wheels[3].slipAngle, off)) end
    else ctl.brake = BRK; if not D.v0 then D.v0 = v; D.p0 = c.position:clone(); D.b0 = D.t end; ctl.clutch = 0
      if v < 2 then log(string.format('DRIVE stopped from %.0f km/h in %.1f m and %.2f s', D.v0, c.position:distance(D.p0), D.t-D.b0)); log('DRIVE end'); D.done = true end end
  end
  if D.t > 6 and v < 5 and D.phase == 'go' then log('DRIVE stuck, giving up'); D.done = true end
  if TESTMODE == 'straight' and v >= 96.5 and not D.at60 then D.at60 = true; tele('AT60MPH') end
  if D.t - D.last > (2) then D.last = D.t; local r=''; for k=0,3 do local w=c.wheels[k]; r=r..string.format(' w%d t%.2f c%.2f tr%.3f sl%.1f', k, w.toeIn or 0, w.camber or 0, w.suspensionTravel, w.slipAngle or 0) end
    local rot = ''; for _, nn in ipairs({'WHEEL_LR','WHEEL_RR'}) do local m = ac.findNodes('carRoot:0'):findNodes(nn); end
    log(string.format('DRIVE t %.1f %s v %.1f rpm %.0f g%d off %.4f latG %.2f lonG %.2f yaw %.3f ride %.3f %.3f%s', D.t, D.phase, v, c.rpm, c.gear, off, c.acceleration.x, c.acceleration.z, c.localAngularVelocity.y, c.rideHeight[0], c.rideHeight[1], r)) end
  return D.done
end
local K = nil
local function crash(dt, s)
  local c = ac.getCar(0); if not K then K = {t=0, sh=0} end
  K.t = K.t + dt; K.sh = math.max(0, K.sh - dt); ctl.handbrake = 0; ctl.gearUp = false; ctl.clutch = 1; ctl.steer = 0
  if K.hit then                                                  -- wait, then back away from the barrier so the pictures show the car
    local q = K.t - K.hit; ctl.gas = 0; ctl.brake = q < 1.4 and 1 or 0; ctl.clutch = 0; ctl.gearDown = false
    if q > 1.4 and c.gear > -1 then if K.sh <= 0 then ctl.gearDown = true; K.sh = .3 end
    elseif c.gear == -1 and q < 7 then ctl.clutch = math.min(1, (q-2.2)*.6); ctl.gas = .55; ctl.steer = 0 end
    if q > 7 then ctl.brake = 1 end
    return q > 8.2 end
  ctl.brake = 0; ctl.gas = c.speedKmh < s.crash and 1 or (c.speedKmh > s.crash + 1 and 0 or .25)
  if c.gear < 1 or (c.rpm > 5600 and c.gear < 4) then if K.sh <= 0 then ctl.gearUp = true; K.sh = .5 end end
  if c.gear == 1 and c.speedKmh < 12 then ctl.clutch = math.min(1, .25 + K.t*.9) end
  if c.collidedWith >= 0 then K.hit = K.t; log(string.format('CRASH at %.1f km/h (%.1f mph) after %.1f s', c.speedKmh, c.speedKmh/1.609, K.t)) end
  return K.t > 30
end
local function act(s)
  if s.head ~= nil then ac.setHeadlights(s.head) end
  if s.ex then for k, v in pairs(s.ex) do ac.setExtraSwitch(k, v) end end
  if s.sig ~= nil then ac.setTurningLights(s.sig and ac.TurningLights.Hazards or ac.TurningLights.None) end
  if s.wip ~= nil then ac.setWiperMode(s.wip) end
  if s.time then ac.setWeatherTimeOffset(s.time*3600, true) end
end
local function sim_fps() return ac.getSim().fps or 0 end
tele = function(n)
  local c = ac.getCar(0); local r = ''
  for k=0,3 do local w=c.wheels[k]; r = r..string.format(' | w%d toe %.3f camber %.3f travel %.4f load %.0f', k, w.toeIn or 0, w.camber or 0, w.suspensionTravel or 0, w.load or 0) end
  log(string.format('%s fps %.0f cpu %.1f ms', n, sim_fps(), 0)); do local g = ac.getCar(0); log(string.format('NOVADMG dmgz front %.1f rear %.1f left %.1f right %.1f / %.1f', g.damage[0], g.damage[1], g.damage[2], g.damage[3], g.damage[4])) end; log(string.format('%s rpm %.0f speed %.1f fuel %.1f water %.0f bat %.1f oil %.2f gear %d ride %.4f %.4f pitchlook %.5f side %.2f %.2f %.2f look %.2f %.2f %.2f', n, c.rpm, c.speedKmh, c.fuel, c.waterTemperature, c.batteryVoltage or 0, c.oilPressure or 0, c.gear, c.rideHeight[0], c.rideHeight[1], c.look.y, c.side.x, c.side.y, c.side.z, c.look.x, c.look.y, c.look.z)..r)
  for _, nn in ipairs({'ARROW_SPEED','ARROW_RPM','ARROW_FUEL','ARROW_WATER','ARROW_VOLTS','ARROW_OIL','CLOCK_HOUR','CLOCK_MIN','DOOR_L','DOOR_R','MOTORHOOD','REAR_HOOD','WIPER_L','WHEEL_LF','WHEEL_LR','WHEEL_RR','BODY'}) do
    local m = ac.findNodes('carRoot:0'):findNodes(nn); if m and #m > 0 then local tr = m:getTransformationRaw(); if tr then log(string.format('NODE %s %s side %.4f %.4f %.4f up %.4f %.4f %.4f look %.4f %.4f %.4f pos %.4f %.4f %.4f', n, nn, tr.side.x, tr.side.y, tr.side.z, tr.up.x, tr.up.y, tr.up.z, tr.look.x, tr.look.y, tr.look.z, tr.position.x, tr.position.y, tr.position.z)) end end
  end
end
function script.update(dt)
  total = total + dt
  if total > LIMIT then log('TIMEOUT'); ac.shutdownAssettoCorsa(); total = -9999 return end
  local sim = ac.getSim()
  if not started then
    if sim.isInMainMenu then ac.tryToStart() end
    if total > 6 and not sim.isInMainMenu then started = true; t = 0; ctl = ac.overrideCarControls(0); log('started') end
    return
  end
  local s = shots[i]
  if ctl then ctl.brake = (s and s.brake) or 0; ctl.gas = (s and s.gas) or 0; ctl.clutch = 0; ctl.handbrake = 1; if s and s.steer then ctl.steer = s.steer end end
  if s and s.shift and ctl then s.sh = (s.sh or 0) + dt; ctl.clutch = 0; ctl.gearUp = s.sh > .8 and s.sh < .85 end
  if s and s.crash and not s.finished then if crash(dt, s) then s.finished = true; t = 0; state = 'wait' end return end
  if s and s.drive and not s.finished then if drive(dt) then s.finished = true; t = 0 else return end end
  t = t - dt
  if s and s.cam ~= 'cockpit' and cam then place(s) end
  if t > 0 then return end
  if state == 'shoot' then
    state = 'busy'; tele(s.n)
    ac.makeScreenshot(P..s.n..'.jpg', ac.ScreenshotFormat.JPG, function(e) log('SHOT '..s.n..' '..tostring(e)); state = 'wait' end); t = 0.1; return
  end
  if state == 'busy' then return end
  i = i + 1; s = shots[i]
  if not s then log('DONE'); if cam then cam:dispose() end; ac.shutdownAssettoCorsa(); t = 999; return end
  act(s); if s.drive or s.crash then if cam then cam:dispose(); cam = nil end; ac.setCurrentCamera(ac.CameraMode.Drivable); state = 'shoot'; t = 0; return end; place(s); state = 'shoot'; t = s.wait or 1.2
end
function script.windowMain(dt) end
