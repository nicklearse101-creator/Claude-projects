---
name: reference-roblox-live-place-readonly-copy
description: "Live Road to Everything place (v130+) is readable in its open Studio window; copy models out with SerializationService, no Open Cloud scope needed"
metadata:
  node_type: memory
  type: reference
  originSessionId: 5ad96bde-24db-4311-a50f-78bd9c362689
  modified: 2026-12-15T15:45:45.153Z
---

15 Dec 2026: I wrongly told Nik that the live v130 Workspace couldn't be accessed (I blamed the missing `legacy-asset:manage` scope). He pointed out that I had been working in it. The live place is open in Studio (placeId 99794120798981), and reading it never changes it.

Read-only copy route (tested): in the live Studio Edit DataModel, `game:GetService("SerializationService"):SerializeInstancesAsync({model})` returns a buffer and leaves the place untouched.
- Still to solve: moving the buffer to another Studio instance, i.e. base64 through a tool result, then `DeserializeInstancesAsync`. This is token-heavy, so do it per model.
- Before transferring anything, compare signatures (descendant count + size sum). The 7 shop interiors matched v115 exactly, so they needed no transfer.

Use it for the castle and park refresh when Nik says they are finished. See [[roblox-road-to-everything-project]] and [[feedback-no-false-blame-tool-denials]].
