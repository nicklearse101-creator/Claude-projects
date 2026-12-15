---
name: feedback-commercial-kits-standalone
description: "Roblox Creator Store products: scripts may ship in kits/builders; every kit needs clear install instructions and must run without AI agents (Nik 15 Dec)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5ad96bde-24db-4311-a50f-78bd9c362689
  modified: 2026-12-15T15:19:34.726Z
---

Nik 15 Dec 2026, during the commercial-asset prep (Road to Everything):
1. "Scripts can be included in the builders": products may contain scripts (installers, builder ModuleScripts). They must still follow the Creator Store script rules: readable, no require(id), loadstring, remote code.
2. "All kits should come with clear installing instructions and not be dependent on AI agents to run."

**Why:** buyers only get the model. Anything that needs MCP, Lune or an agent to set up is not a working product.

**How to apply:**
- Every kit or pack ships a README StringValue inside it, plus the listing text (Commercial_Assets/INSTRUCTIONS.md).
- Anything built by a fit or dressing script during prep is baked into the model, or shipped as a builder that runs from Studio's Command Bar with one copy-paste line.
- Test that exact line in a clean setup before calling it done.

See [[roblox-road-to-everything-project]].
