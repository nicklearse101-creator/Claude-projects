-- Nova Controls: buttons for the doors, bonnet, tailgate and lights of the Vauxhall Nova GTE. Does nothing by itself.
local CAR = 'vauxhall_nova_gte_1989'
local function button(label, on, action)
  if ui.button((on and 'Shut ' or 'Open ') .. label, vec2(124, 30)) then action(not on) end
end
function script.windowMain(dt)
  local car = ac.getCar(0)
  if not car or ac.getCarID(0) ~= CAR then ui.text('Select the Nova GTE.') return end
  if math.abs(car.speedKmh) > 3 then ui.text('Stop first.') return end
  button('left door', car.extraC, function(v) ac.setExtraSwitch(2, v) end)
  ui.sameLine()
  button('right door', car.extraD, function(v) ac.setExtraSwitch(3, v) end)
  button('bonnet', car.extraA, function(v) ac.setExtraSwitch(0, v) end)
  ui.sameLine()
  button('tailgate', car.extraB, function(v) ac.setExtraSwitch(1, v) end)
  if ui.button(car.headlightsActive and 'Lights off' or 'Lights on', vec2(124, 30)) then ac.setHeadlights(not car.headlightsActive) end
  ui.sameLine()
  local hz = car.hazardLights
  if ui.button(hz and 'Hazards off' or 'Hazards on', vec2(124, 30)) then ac.setTurningLights(hz and ac.TurningLights.None or ac.TurningLights.Hazards) end
end
