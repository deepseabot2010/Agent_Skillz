---
name: video-release-delivery-kits
description: Prepare versioned video handoff packages with media, captions, cover artwork, metadata, rights checks and release receipts. Use for delivery readiness and authorized release preparation, not implicit publishing.
---

# Video Release & Delivery Kits

Read [workflow.md](references/workflow.md) and initialize [release-plan.json](assets/release-plan.json). Bind the actual reviewed export, captions, cover, metadata, destination, versions/hashes and user instruction. There is no preset account, storage provider, naming convention or publication destination.

Distinguish media production, creative acceptance, technical checks, package creation, transfer, processing, scheduled and published states. A posting kit is preparation, not publication authority. Missing review/rights/consent/feature evidence remains visible; never fill those gates with fabricated pass values. Publicizing private content, live writes, communications and paid services require applicable instruction.

`scripts/build_kit.py <manifest.json> --out <new-kit-folder>` copies local selected files into a fresh package, verifies hashes and writes a receipt. It performs no network calls, platform checks, creative review, rights certification or publication. Source files and metadata stay unchanged. Use filenames/metadata safe for the intended audience and store sensitive operational evidence separately.

For authorized transfers/releases, use an available supported destination interface, preserve sharing/visibility, inspect saved state and bind the provider object ID. Reconcile unknown writes before retrying. Deliver directly accessible finished media and the package/receipt, including exact coverage and unresolved limits. Source masters stay separate from working revisions.
