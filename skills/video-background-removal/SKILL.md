---
name: video-background-removal
description: Remove or replace backgrounds in recorded human video using a local matting workflow, preserving sources and reviewing moving edges. Use for interview cleanup and compositing, not face generation.
---

# Video Background Removal

Read [workflow.md](references/workflow.md) before processing and initialize [matting-job.json](assets/matting-job.json). Use a supplied human-video clip and intended background treatment. Preserve the original; produce a separate alpha-mask revision and deliberately compose it with the real foreground. This is human matting, not arbitrary object retention, relighting or reconstruction of hidden body detail.

The optional `scripts/matte_video.py` runs a user-supplied compatible RVM ONNX model locally, with explicit tools/paths and cut resets. It requires separately installed NumPy, ONNX Runtime and FFmpeg/ffprobe; no weights, binaries or third-party code are bundled and nothing is auto-downloaded. Check model provenance/license before use or redistribution. If dependencies/model are unavailable, provide a concrete editor-based plan or bounded setup instructions instead of claiming an output.

Test a short passage containing difficult hands/hair/clothing boundaries and every camera angle. Process frames sequentially with recurrent memory within a shot and reset at explicit hard-cut frame indices. Inspect temporal edges, halos, foreground loss and seams in motion; a successful encode or sampled still is not proof of clean matting. Keep a natural-room alternative when replacement reduces realism.

Record exact source/model/output hashes, frame/timestamp scope, parameters, cuts, actual review coverage and unresolved limitations. Preserve original soundtrack separately during picture processing and reattach it intentionally; never silently lose speech. Do not upload footage, buy services or generate a new identity without authority.
