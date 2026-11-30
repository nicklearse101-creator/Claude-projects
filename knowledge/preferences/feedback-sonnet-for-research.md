---
name: feedback-sonnet-for-research
description: "EVERY subagent (research, search, explore, web-fetch, review, anything besides the main session) runs on Sonnet 5.5 (model \"sonnet\"); main session keeps judgement and code"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 72978f4c-01cc-4374-ab94-5183fa936984
  modified: 2026-11-30T11:15:59.929Z
---

Pass `model: "sonnet"` (Sonnet 5.5) on EVERY Agent call - research, web-fetch, explore, review, test or any other
subagent, including the agents skills launch. Only the main session runs on the main model.

**Why:** Nik 2026-11-18: Sonnet is more cost effective for research agents. Widened 2026-11-30: "Any agents used
besides our main one should be sonnet 5.5" (a web-fetch agent had run on the default model).

**How to apply:** no exceptions unless Nik says so; if a task seems to need more, say so and ask. Still lean on
research per [[feedback-use-research-tool]].
