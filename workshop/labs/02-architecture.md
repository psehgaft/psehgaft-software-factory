# Architecture and sizing

Review [architecture](../reference/architecture.md) and [sizing](../reference/sizing.md). Classify a task tracker as Small, a multi-tenant service as Medium, and a regulated distributed platform by risk and domains. Open the [calculators](../calculators.html). With 4 S, 2 M, 1 L and 1 XL, expect 1,390M tokens, 1,112M input, 278M output and $4,448 API cost at $2/$8 per million. Change concurrency and compare KV cache. Record assumptions and a hardware decision.

## Checkpoint
Explain why total tokens do not determine GPU count.
