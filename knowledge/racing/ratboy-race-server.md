---
name: ratboy-race-server
description: "RATBOY's race-server Server Manager web address and when it's online - where Ratty's Racing race-night results live"
metadata:
  node_type: memory
  type: reference
  originSessionId: 697f937a-51fc-411b-a08d-68df19522080
  modified: 2026-09-24T22:08:23.557Z
---

Online usually **Thursdays and Sundays 19:30-22:00 UK time** only (Nik,
2026-09-24); outside that it times out. Race-night results live there,
not on Nik's own server (`[race server]`, which hosts the
Sunday/Thursday/GT3/Drift practice servers).

Nik said yes to a
one-off scheduled task, `fetch-ratboy-race2-results`, firing Sun
2026-09-27 19:45 (retries every ~10 min until 22:00; re-arms itself if it
started outside the window). If asked about it, check
`list_task_runs` / the capture's report for a "fetched later" section.
