---
name: recording-setup-media-ingest
description: Set up microphones and cameras, troubleshoot capture routes, check test recordings and ingest takes with verified copies. Use for recording preparation and media organization, not synthetic voice generation.
---

# Recording Setup & Media Ingest

Read [workflow.md](references/workflow.md). Start from actual device models, operating system, connections, app and recording goal. Use [capture-plan.json](assets/capture-plan.json); no microphone, camera, room gain or device ecosystem is assumed. Verify current manufacturer guidance for the exact model/firmware rather than substituting a similarly named product.

Separate device presence, input selection, pairing, channel mapping, test signal, recorded-file quality and audiovisual sync. Seeing a device in an inventory does not prove its signal was recorded. Calibrate in the user's room using a short representative test before committing a long take. Do not change permissions, start recording people or purchase adapters/services beyond the request's authority.

Preserve originals and organize working copies. `scripts/ingest.py <source> --out <new-take-folder>` performs a local hash-verified copy and receipt with no device control, deletion or upload. It refuses existing folders. External probe/analysis tools may help when installed, but their outputs are technical evidence, not proof of listening or intelligibility.

Deliver the route/configuration, actual tests, unresolved channel/sync/quality gaps, original/working-file identity and next concrete action. Keep hardware IDs, account details, recordings and private paths in the user's private workspace. No always-listening process or unattended recorder is installed.
