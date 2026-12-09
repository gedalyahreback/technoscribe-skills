# The TechnoScribe Agent Skills Library

Reusable AI workflows, packaged individually for compatible agent environments.

| Skill | Version | Source | Download |
|---|---|---|---|
| Color Decompression | 0.3.0 | [SKILL.md](skills/color-decompression/SKILL.md) | [ZIP](downloads/color-decompression-v0.3.0.zip?raw=true) |
| Vector Drawing & Geometric Inference | 1.0 | [SKILL.md](skills/vector-drawing-geometric-inference/SKILL.md) | [ZIP](downloads/vector-drawing-geometric-inference-v1.0.zip?raw=true) |
| Dual-Track Editorial | 1.0 | [SKILL.md](skills/dual-track-editorial/SKILL.md) | [ZIP](downloads/dual-track-editorial-v1.0.zip?raw=true) |

## Installation
Inspect the instructions and any executable scripts first. Download an individual ZIP, not the entire repository. Extract the skill folder into your agent's skills directory (Codex: `~/.agents/skills/`; Claude Code: `~/.claude/skills/`; Gemini CLI: `~/.gemini/skills/`), or upload the ZIP using a supported ChatGPT or Claude Skills interface. Check current platform documentation and permissions. Installation has not been independently tested on every platform.

See the [Agent Skills specification](https://agentskills.io/specification) and [catalog](catalog.json). Optional color-analysis Python script requires Pillow and NumPy. The public color package excludes the private calibration dataset.

## Versioning
Each skill has its own source folder and versioned ZIP. The initial repository packages reproduce the recovered skill instructions and supporting files with regenerated archive containers. The original archive bytes are not preserved. Review every skill before public distribution. No open-source license has been selected; public visibility alone does not grant unrestricted reuse. Third-party sources retain their own terms.

Website: https://thetechnoscribe.com/skills/
