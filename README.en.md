# AgentSkills

[中文](README.md) · English · [Registry](registry.json)

A task-oriented collection of my own skills, forks and selected third-party projects.

## Projects and forks

### [Physics Experiment Project Book](https://github.com/Qbqio/physics-experiment-project-book) · Original skill

Review physics competition reports, figures, significant digits and uncertainty.

> Example: Check the abstract against my measurements. Flag unsupported claims and list missing measurements without inventing data.

[Pinned revision `9d8d1a8`](https://github.com/Qbqio/physics-experiment-project-book/tree/9d8d1a8a6a5accd3ef4dc34055187a5cfcc2aae1)

### [WorkBuddy Bridge](https://github.com/Qbqio/workbuddy-bridge) · Fork

Delegate tasks from Codex on Windows, recover results and queue documents for review without forced restarts.

Read the [Windows setup guide](https://github.com/Qbqio/workbuddy-bridge) first. Use `bin/local.mjs` and check connectivity with `workbuddy_status(launch=false)`.

[Pinned revision `582e90b`](https://github.com/Qbqio/workbuddy-bridge/tree/582e90be20c021060ea1f23031030038e2f967a0) · [Upstream](https://github.com/luoliabalabala/workbuddy-bridge)

### [REA](https://github.com/Qbqio/rea) · Fork

Explore the local software analysis toolkit and its upstream documentation.

[Upstream](https://github.com/morluto/rea) · Link only

## Clone the two submodules

For a single project, use its repository above. These commands fetch the pinned physics skill and WorkBuddy Bridge without installing plugins or starting services.

```sh
git clone --recurse-submodules https://github.com/Qbqio/AgentSkills.git
cd AgentSkills
git submodule status
```

After a regular clone, run `git submodule update --init --recursive` from the repository root.

## Third-party projects

### Presentations

| Project | Use case |
|---|---|
| [SlideMuse](https://github.com/helloo1568/slidemuse) | Turn notes into slides or reconstruct editable PPTX pages. |
| [PPT Master](https://github.com/hugohe3/ppt-master) | Design slides in SVG and export them to PPTX. |

### Video

| Project | Use case |
|---|---|
| [sy-style-100](https://github.com/xiaoxiong20xx-code/sy-style-100) | Browse video examples rendered from code. |
| [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | Plan shots and build product videos with Remotion. |
| [RuiC Motion Reel](https://github.com/HRuiCcc/RuiC-motion-reel) | Animate typography and motion graphics. |
| [RuiC Pixel Explainer](https://github.com/HRuiCcc/RuiC-pixel-explainer) | Explain concepts with pixel-art scenes. |
| [Anything2Explainer](https://github.com/Vincentwei1021/anything2explainer) | Create animated explainers. The toolkit has noncommercial terms. |
| [Video Use](https://github.com/browser-use/video-use) | Transcribe, edit and grade existing footage. |

### Interface design

| Project | Use case |
|---|---|
| [Finesse Brief](https://github.com/mouse-lin/finesse-brief) | Scope a workbench before building its interface. |
| [Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Build a frontend from a design brief. |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Review layouts, typography and visual details. |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Explore palettes, typography and design systems. |

### Developer tools

| Project | Use case |
|---|---|
| [EasyEDA API](https://github.com/easyeda/easyeda-api-skill) | Find EasyEDA Pro API references and extension examples. |

## Scope and licensing

Third-party entries link to their maintainers. Check each project’s terms, including font and asset licenses, before use or redistribution. This index grants no additional rights.

Update [registry.json](registry.json) and both READMEs together. Run `python scripts/check.py` to check the catalog and submodules.
