# Grok integration roadmap

[Repository overview](../README.md) · [Current architecture](architecture.md)

The proposed work adds Grok to a studio with real shot queues, a MiniMax H3 baseline, local post-production and review evidence. Grok for Builders support would fund a bounded evaluation and the engineering work required to turn the best-performing routes into maintainable adapters. This page describes planned work and acceptance criteria.

## 1. Grok API for planning and visual review

Use the Responses API with schema-constrained output to draft shot plans and propose retakes.[2] Start with an adapter between the existing script contract and director plan. Validate shot IDs, durations, reference IDs and any edits against the local contract before a draft enters a queue.

Run a separate visual-review experiment using supported image inputs from sampled frames.[3] The reviewer returns typed findings for identity, costume, scene continuity and prompt adherence, with frame references and a confidence field. A human compares those findings with stored QA results. Review output stays advisory and has no permission to change G3.

**Pilot acceptance.** Evaluate a fixed 12-shot set with labeled defects. Record schema-valid rate, verified finding precision and recall by dimension, review time, latency and cost. Require valid contracts for every accepted draft, a recorded reviewer decision for every proposed retake, and regression coverage for invalid output, timeouts and ambiguous findings.

## 2. Grok Build for scoped development

Grok Build supports headless terminal runs for scripting and CI.[1] Evaluate it on narrowly scoped engineering tasks such as a failing adapter fixture, a media regression or a receipt-schema change. Give each task a branch or worktree, acceptance commands and a bounded file scope. Collect the resulting patch, test output and run metadata for an independent review before merge.

**Pilot acceptance.** Run three representative tasks and retain a reproducible regression result for each accepted patch. Compare reviewer time, completed acceptance checks and regressions found. The development environment uses sanitized fixtures and excludes production credentials. Provider calls and publishing remain operator-controlled operations.

## 3. Grok Imagine for keyframes and short clips

The documented image-generation API supports controllable aspect ratio and resolution, and the video API can animate a source image.[4][5] Add a keyframe candidate route behind the existing image-provider contract. Start with shot-specific plates, compositions and framing variants. Use only cleared references. Keep approved continuity assets immutable and store generated candidates as separate artifacts.

Use approved candidate frames in an opt-in image-to-video trial. Record job status, resolved model, returned media properties, latency and spend. Validate output with ffprobe, route candidate clips to the existing QC Desk, and compare with matched H3 references under the same creative brief. Define spend ceilings before the trial and capture failed or unusable outputs in the cost record.

**Pilot acceptance.** Run a paired comparison across wide, action and identity-sensitive shots with a human-controlled budget. Measure identity and costume consistency, scene and motion quality, accepted-shot rate and cost per accepted shot. Promote a route only after human review, trace completeness and delivery checks. Preserve provider-specific currencies and expose any conversion assumptions when comparing costs.

## Shared integration controls

- Use official developer credentials at runtime and keep request bodies, signed URLs and credentials out of public receipts.
- Record provider, resolved model, input and output fingerprints, observed usage, elapsed time and the decision on each candidate.
- Cover failure handling before enabling live calls. Include invalid structured output, timeout, rate limit, budget exhaustion and partial job recovery.
- Confirm model availability, prices and approved asset use when beginning the pilot.

## Sources

[1] https://docs.grok.com/build — Agents Window overview
[2] https://docs.grok.com/developers/model-capabilities/text/structured-outputs — Structured outputs
[3] https://docs.grok.com/developers/model-capabilities/images/understanding — Image understanding
[4] https://docs.grok.com/developers/model-capabilities/images/generation — Image generation
[5] https://docs.grok.com/developers/model-capabilities/video/image-to-video — Image-to-video
