---
name: feedback-wipers-wtcc-first
description: For any wiper or rain work start from the WTCC cars (AC_Wiper_Project) and test from the cockpit as well as outside
metadata:
  type: feedback
---

For anything about wipers in Assetto Corsa, first read `D:/Claude/AC_Wiper_Project` and the `ext_config.ini` of an installed car that works, and copy that. Check the result from the cockpit, from outside and at the rear.

**Why:** 28 Dec 2026 on the Nova I tested theories for half an hour before reading it, and Nik had to say "look at how we did the wtcc cars". I had also called the wipers fixed because the setting was there, while Nik was watching them not work.

**How to apply:** the windscreen's `[WIPERS_TRACE_...]` section must be the last one: from inside, the game keeps one mask and the last wins. If stuck, strip the config to the working car's lines and add the rest back in halves. `car_cabin` in the script library checks it. See [[skill-car-to-assetto-corsa]], [[nova-gte-project]], [[feedback-ac-native-first]].
