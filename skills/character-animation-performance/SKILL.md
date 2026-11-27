---
name: character-animation-performance
description: Animate a supplied character with purposeful gestures, gaze, expressions and visual beats while preserving identity. Use for character performances and motion review, not automatic rig creation.
---

# Character Animation & Performance

Read [workflow.md](references/workflow.md). Inventory the user's actual model/rig, animation clips, morph targets, materials, renderer and identity constraints in [performance-plan.json](assets/performance-plan.json). No character design, geometry, palette, skeleton, voice or brand is bundled.

Inspect model metadata and render representative tests before claiming a capability. A named expression in code is not supported until it visibly renders. Do not assume arbitrary retargeting, lip-sync, blend shapes or finger control. If the rig cannot perform a request, propose a supported gesture or explain the required rigging work instead of changing identity silently.

Map gestures, eyes/gaze and pauses to narrative and soundtrack beats. Use deterministic frame/time-based motion, reset transforms from a known rest pose, blend deliberately and return to a stable end state. Avoid cumulative transforms, constant waving or gaze with no target. Keep gestures coordinated with actual graphics and frame composition in every requested aspect ratio.

Preview motion intervals, then render the requested deliverable with available tools. Review intersections, eye visibility, feet/floor contact, framing, seams, timing and end-pose continuity in motion. Still frames do not prove transitions/lip-sync. Preserve source models and approved renders; requested animation is not permission for a new likeness, voice clone, paid asset purchase or publication.
