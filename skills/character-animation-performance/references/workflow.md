# Rig-aware performance workflow

Inventory asset origin/license, model version/hash, units/up-axis, skeleton/hierarchy, rest pose, animation clip names/durations, morph/material controls and tested renderer version. Use the user's identity lock for geometry, proportions, facial features, colors and accessories. Changes outside the requested performance need an explicit design decision.

Make a capability matrix: requested effect, actual rig control, representative preview interval and observed result/limit. A rigid model may support head/body transforms but not mouth articulation. Do not fake lip-sync by implying a simple open/close loop follows speech; actual phoneme alignment needs supported controls, audio and review.

Create a beat sheet with time range, story purpose, gesture/expression, gaze target, graphic cue, transition and recovery pose. Keep gestures sparse enough to be meaningful. Pointing needs a visible target and timing with the target's arrival; jumps and floor effects need believable takeoff/landing and actual sound cues where requested. Blend clips/procedural layers while preserving rest scale and locomotion constraints.

Use frame-based evaluation for deterministic renders. Test representative start/middle/end intervals and both sides of loops/cuts. Validate every requested aspect ratio independently for crops and text. Cache only against all relevant model/props/renderer/audio inputs. Distinguish silent motion tests from voiced final media. Review genuine motion and audio coverage before delivery; do not treat a controller method name as evidence that an expression exists.
