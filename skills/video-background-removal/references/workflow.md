# Local matting and compositing

The included adapter targets the RVM ONNX interface documented by the [upstream inference guide](https://github.com/PeterL1n/RobustVideoMatting/blob/master/documentation/inference.md). Primary source checked 2026-11-26. Upstream code is [GPL-3.0](https://github.com/PeterL1n/RobustVideoMatting/blob/master/LICENSE); model provenance/terms and any downstream distribution need their own review. The MIT license here covers our original adapter/instructions, not the external project or weights.

Use an isolated environment you control. Install NumPy and ONNX Runtime from their official package distributions only when setup is authorized, record exact installed versions, and provide a locally reviewed compatible model. No dependency/model installer is embedded. For the supported tensor contract see the adapter's --help and upstream guide. CLI example from this skill folder:

```sh
python3 scripts/matte_video.py --input /path/to/source.mp4 --model /path/to/model.onnx --out /path/to/new-matting-run --cuts 240,480
```

--out must be new. The adapter first normalizes picture timestamps to the selected constant frame rate (source average unless --fps is supplied); VFR sources therefore need timing/frame-index review. Rotation metadata is not applied by this adapter; normalize orientation deliberately when required and review the result before compositing. Cut indices refer to this normalized picture sequence, not arbitrary source/container frame numbers. It writes alpha.mkv and foreground.mkv without audio, a normalized source-picture copy and a receipt. Use source picture RGB with the alpha for the solid subject; predicted foreground can decontaminate boundaries. Reattach the original soundtrack using verified timestamps and check sync. Do not call a resampled sequence a lossless source copy.

Choose downsample ratio by preview rather than assuming one value works at every size. Review every cut and rapid movement. Chairs/props may disappear; account for them in framing, masks or composition. Match background perspective, subject scale, eye line, softness and lighting; don't hide missing edges with a heavy halo/shadow. Preserve original input bytes and report any frame/timing change.

The adapter has a wall-clock timeout enforced in a worker process and refuses an existing run folder. Partial outputs/failure receipts remain for diagnosis; do not present them as finished. Actual human edge acceptance requires supplied footage and visual review. No such review is implied by synthetic runtime tests.
