# Production case studies

[Repository overview](../README.md) · [Machine-readable evidence](../evidence/production-cases.json)

The studio has on-disk review cuts for EP01–EP06. Each of those six files was decoded and inspected with ffprobe for this showcase. The cases below describe specific recorded runs. The downloadable files are selected visual derivatives suitable for inspecting the workflow.

## EP06 — four live generations to a review cut

The episode folder contains the script, director plan, a four-shot queue and generation receipts. The queue uses a reference-conditioned generation mode. The live receipt and cost ledger agree on all four jobs. Each downloaded shot file matches its recorded output SHA-256.

| Shot | Requested duration | Recorded generation cost | Recorded latency | Clip check |
| --- | ---: | ---: | ---: | --- |
| S01 | 8 s | CNY 0.72 | 39,084 ms | SHA-256 matches |
| S02 | 4 s | CNY 0.36 | 21,724 ms | SHA-256 matches |
| S03 | 6 s | CNY 0.54 | 33,691 ms | SHA-256 matches |
| S04 | 6 s | CNY 0.54 | 31,315 ms | SHA-256 matches |
| **Total** | **24 s** | **CNY 2.16** | | **4 matches** |

The watch cut decodes to 615 frames at 24 fps and 1344 × 768. The file contains AAC audio. ffprobe reports 25.67 seconds for the container and 25.625 seconds for the video stream. The delivery receipt records four cues for the subtitled variant and retains `g3=false` and `canPublish=false`. The CNY figure covers the recorded generation calls in this case.

![Four frames extracted from the real EP06 review cut](../assets/ep06-frames.jpg)

The sample is a six-second, silent re-encode from the watch cut at 12 seconds. It keeps the original shot order. [Download the MP4 excerpt](../assets/ep06-excerpt.mp4)

**Evidence used.** EP06 `ShotQueue.json`, `LIVE_RECEIPT.json`, `COST_LEDGER.json`, `EP06_DELIVERY.json`, the local shot files and an ffprobe run against the actual video.

## EP03 — rebuild an edit using an existing retake

The recut workflow reused the EP03/S01 retake, mixed its dialogue and built new edit, subtitle and loudness variants. Its receipt records zero new generation requests and a separate destination. The original watch cut and the derivative were both present and decoded to 696 frames and 29.00 seconds each.

![Original and derivative EP03 frames at the same point on their review timelines](../assets/ep03-recut.jpg)

Both frames are sampled at 2.50 seconds. They illustrate the replacement's change in framing and scene context. The visual comparison is an editorial review artifact.

**Evidence used.** `EP03_RECUT.json`, the original and derivative watch cuts, their ffprobe results and the `ep03-recut.ts` destination guard.

## Unpaid automation — 30 recorded steps

A stored factory receipt records 30 successful step executions and zero failed steps with `paid=false`. Its steps include script contracts, director plans, shot queues, QC aggregation, retake planning, and packaging checks. The status of a step refers to whether its process ran. Creative acceptance and release approval are tracked by their own gates, and that run records `g3=false`.

**Evidence used.** The stored `FACTORY_RUN.json` receipt, summarized in the evidence export.

## QC Desk captures

The studio's original static renderer was run in an isolated workspace with selected, sanitized production measurements. The headings were translated for this showcase. The row values, thresholds and gate labels come from the rendered report. These are diagnostics from recorded runs and cover their displayed subjects.

- Sampled identity scores and per-shot verdicts. [View identity panel](../assets/qc-identity.jpg)
- Motion and lighting samples, delivery audit and packet timing. [View motion and delivery panels](../assets/qc-motion-delivery.jpg)

The evidence export records exact figures, output sizes and SHA-256 hashes for the distributed assets. The local verifier checks those hashes and optionally inspects the public MP4. Historical production claims are traceable to the stored receipts and original local files described above. [Evidence export](../evidence/production-cases.json) · [Verification commands](../README.md#verify-the-included-evidence)
