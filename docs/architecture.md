# Production architecture

[Repository overview](../README.md)

![Control, production, and review paths in the local studio](../assets/architecture.svg)

## Control and execution

The studio uses two layers. The development controller assigns and reviews work using specialist role definitions, a task board and an append-only run ledger. The production CLI reads files, runs a selected workflow, and records the artifacts and receipts downstream steps depend on. Agents can propose and inspect work. The operator owns spending and release decisions.

| Agent role | Handoff |
| --- | --- |
| Architect | Maps planned modules to the current pipeline and defines the evidence expected for a change. |
| Character consistency | Maintains character packs and checks reference use and continuity across shots. |
| Storyboard | Turns narrative intent into framing, camera movement and shot-level direction. |
| Video pipeline | Prepares and inspects shot queues, preflights generation and tracks provider results. |
| Editor | Assembles shots and produces subtitle, dub, loudness and recut variants. |
| QA / G3 and reviewer | Collect shot and episode findings, inspect evidence and route items to review or repair. |
| ComfyUI utility | An available role definition for utility experiments, outside the demonstrated production route. |

OpenCode role files define the handoffs. The controller records work on the task board, uses separate Git worktrees for parallel development tasks, and associates verification with run IDs. These are development coordination mechanisms. Actual shot execution in the cases follows the CLI and persisted files.

## Production path

1. **Plan the episode.** A series bible and script contract hold the story and scene context. Director plans add camera direction and group shots into blocks and beats. Character packs and prior tail frames can supply continuity references to a shot queue.
2. **Generate and collect shots.** The live path submits MiniMax H3 requests, polls jobs and stores clips. Paid requests are gated. An insufficient-balance response can stop the legacy live batch. Receipts record provider outcomes and hashes so generation and editing can be audited separately.
3. **Assemble the review cut.** FFmpeg stitches clips and handles audio, subtitle burning, loudness and delivery re-encodes. ffprobe verifies media properties. An edit or repair writes derivative files under a separate destination.
4. **Review and repair.** Identity, motion, timing and continuity checks produce diagnostic evidence. Vision-model review provides a second opinion. Repair work can re-render a shot or rebuild an edit from an existing candidate. The G3 release decision reads both machine prerequisites and an operator decision on file.

## Technology and verification scope

| Layer | Stack and scope |
| --- | --- |
| Runtime and data | TypeScript on Node.js, JSON contracts and manifests, SHA-256 artifact fingerprints, and a SQLite job-index module. This overview covers the local pipeline and file-backed case artifacts. |
| Live generative video | MiniMax H3. EP06 records four successful calls from the reference-conditioned queue and four exact on-disk clip matches. |
| Other video paths | A local character-layer renderer and Seedance 2.5 adapter expose a shared submit, poll and fetch contract. The older shot router assigns zero production share to Seedance. The concurrent dispatcher and simulated-provider fallback are scoped to implementation and offline tests. |
| LLM and vision | OpenAI-compatible callers support script drafting and advisory visual QC. Stored live visual-review receipts exist for EP02–EP05. Visual-review fields are scoped to the evidence they inspect. |
| Audio and evaluation | Windows SAPI for local narration, LatentSync for lip-sync experiments and rebuilds, and InsightFace embeddings for sampled identity checks. Whisper and mouth-motion signals inform diagnostics. Asset and model dependencies vary by route. |
| Media | FFmpeg and ffprobe for editing, audio processing, subtitles, derivatives and media probes. |

### Implementation map

| Concern | Modules in the studio |
| --- | --- |
| Planning and handoffs | `series/script-contract.ts`, `director/plan.ts`, `conditions/contract.ts`, `shot-queue-build.ts` |
| Job state and providers | `run-ep01-queue.ts`, `workflow/state.ts`, `job-db.ts`, `orchestrator.ts`, `gateway/video-dispatch.ts`, `ep01-live.ts` |
| Evidence and quality | `generation-record.ts`, `identity-full.ts`, `phoneme-eval.ts`, `motion-dense.ts`, `qc-desk.ts` |
| Editing and release | `ffmpeg-concat.ts`, `ep03-recut.ts`, `lipsync-rebuild.ts`, `g3-gate.ts`, `publish-gate.ts` |

## Current engineering boundaries

The inspected G3 evaluation returned `false` with a human decision on file and an unavailable phoneme evaluator. The human decision and any older positive snapshot apply to their own scope and runtime context. EP06 has its own watch-cut receipt. Historical ledgers can also lack latency or input fingerprints. The [case studies](case-studies.md) identify which evidence supports each result and the [roadmap](grok-roadmap.md) describes the proposed integrations.
