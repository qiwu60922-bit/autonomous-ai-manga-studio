# Autonomous AI Manga Studio

A human-supervised production pipeline for animated short drama. It turns scripts, character references and camera plans into generated shots, then assembles them into review cuts with a record of what ran, what it cost and what still needs review.

![Four frames sampled from an existing EP06 review cut](assets/ep06-frames.jpg)

An existing EP06 run produced four MiniMax H3 shots and a 25.67-second cut at 24 fps. A separate EP03 run reused a generated retake, rebuilt the edit and delivered a derivative cut without submitting another generation job. [Watch the EP06 excerpt](assets/ep06-excerpt.mp4) · [Read the run evidence](docs/case-studies.md)

The studio runs in a private production workspace. This repository contains its architecture, selected production evidence, screenshots and a local verifier for the included media.

## Architecture

![Production architecture from agent roles through planning, generation, editing and review](assets/architecture.svg)

The controller delegates planning, continuity, video, editing and QA work through role definitions and file-based handoffs. A TypeScript CLI runs the production steps against explicit shot queues and artifacts. Separate approvals control paid generation and the G3 release gate. See the [architecture and implementation map](docs/architecture.md).

## What is implemented

| Capability | Implementation and evidence |
| --- | --- |
| Shot planning and orchestration | Series and script contracts, director plans, character and scene references, shot queues, and on-disk receipts. |
| Video and model routing | MiniMax H3 is the live generation path demonstrated here. A local character-layer route and a Seedance adapter exist in the provider hub. The multi-provider dispatcher has offline regression coverage for handling a simulated balance error. |
| Post-production | FFmpeg and ffprobe handle assembly, subtitles, loudness, and inspection. Windows SAPI and LatentSync support local dubbing and lip-sync workflows. |
| Quality review | Multi-frame identity checks, continuity and motion diagnostics, advisory vision-model review, repair queues, and a static QC Desk. |
| Cost and provenance | Newer generation receipts record provider and model, recorded cost, latency, and input and output hashes. Older records have gaps. |
| Release control | The inspected G3 evaluation and the EP06 delivery receipt both report `g3=false` and `canPublish=false` in their respective scopes. |

![QC Desk screenshot showing sampled identity checks and the release gate](assets/qc-identity.jpg)

The screenshot comes from the studio's QC Desk renderer using selected production measurements and English labels. [View the motion and delivery panels](assets/qc-motion-delivery.jpg) · [Read the capture notes](docs/case-studies.md#qc-desk-captures)

## Verify the included evidence

Run the following from the repository root with Python 3.9 or newer. The verifier checks the published asset hashes and case totals. It also checks the video stream with ffprobe when requested.

```bash
python scripts/verify_showcase.py
python scripts/verify_showcase.py --probe-media
```

The second command requires FFmpeg's `ffprobe` on your `PATH`. Both commands run offline, without model credentials.

## Grok for Builders roadmap

The proposed integration would use **Grok API** for structured planning and a second vision review, **Grok Build** for scoped engineering tasks and regression review, and **Grok Imagine** for keyframe and image-to-video experiments. Each milestone has a defined input, comparison and go/no-go decision. [Read the Grok integration roadmap](docs/grok-roadmap.md)

## Showcase materials

The included images and excerpt are presented for viewing and evaluation. Third-party tools and models retain their respective terms.
