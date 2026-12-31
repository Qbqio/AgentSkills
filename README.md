# AgentSkills

中文 · [English](README.en.md) · [项目索引](registry.json)

我把自己写的技能、维护的分支和常用的第三方项目放在这里，方便按任务查找。

## 我维护的项目

### [物理实验项目书](https://github.com/Qbqio/physics-experiment-project-book) · 原创技能

根据实验记录梳理项目书，检查图表、有效数字和不确定度。

> 示例请求：请对照实验记录，找出摘要里缺少数据支持的结论。列出需要补测的量，缺失数值留空。

[收录版本 `9d8d1a8`](https://github.com/Qbqio/physics-experiment-project-book/tree/9d8d1a8a6a5accd3ef4dc34055187a5cfcc2aae1)

### [WorkBuddy Bridge](https://github.com/Qbqio/workbuddy-bridge) · Fork

让 Codex 在 Windows 上调用 WorkBuddy，支持派单恢复、文档复核和禁止强制重启。

请先读 [Windows 配置说明](https://github.com/Qbqio/workbuddy-bridge#快速开始)。使用 `bin/local.mjs`，首次检查只调用 `workbuddy_status(launch=false)`。

[收录版本 `582e90b`](https://github.com/Qbqio/workbuddy-bridge/tree/582e90be20c021060ea1f23031030038e2f967a0) · [原仓库](https://github.com/luoliabalabala/workbuddy-bridge)

### [REA](https://github.com/Qbqio/rea) · Fork

查看本地软件分析工具的项目分支和上游说明。

[原仓库](https://github.com/morluto/rea) · 仅提供链接

## 获取两个子模块

只想用一个项目时，直接打开上方仓库。以下命令会下载物理实验技能与 WorkBuddy Bridge 的固定版本，不会安装插件、修改客户端或启动服务。

```sh
git clone --recurse-submodules https://github.com/Qbqio/AgentSkills.git
cd AgentSkills
git submodule status
```

普通克隆后，可在仓库根目录运行 `git submodule update --init --recursive` 补齐文件。

## 第三方项目

### 演示文稿

| 项目 | 适用任务 |
|---|---|
| [SlideMuse](https://github.com/helloo1568/slidemuse) | 把论文或笔记做成幻灯片，或将现有页面还原成可编辑的 PPTX。 |
| [PPT Master](https://github.com/hugohe3/ppt-master) | 从材料生成 SVG 页面，再导出 PPTX。 |

### 视频制作

| 项目 | 适用任务 |
|---|---|
| [sy-style-100](https://github.com/xiaoxiong20xx-code/sy-style-100) | 查看用代码渲染的视频案例，按风格挑选示例。 |
| [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 用镜头设计和 Remotion 制作产品短片。 |
| [RuiC Motion Reel](https://github.com/HRuiCcc/RuiC-motion-reel) | 用代码制作动态排版和图形短片。 |
| [RuiC Pixel Explainer](https://github.com/HRuiCcc/RuiC-pixel-explainer) | 用像素风场景讲解概念。 |
| [Anything2Explainer](https://github.com/Vincentwei1021/anything2explainer) | 制作动态图解。工具采用非商业许可，商用前请查阅上游条款。 |
| [Video Use](https://github.com/browser-use/video-use) | 转写、剪辑和调色已有视频素材。 |

### 界面设计

| 项目 | 适用任务 |
|---|---|
| [Finesse Brief](https://github.com/mouse-lin/finesse-brief) | 把一句需求展开为工作台功能和页面说明。 |
| [Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | 根据需求编写前端界面。 |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | 检查页面布局、字体和视觉细节。 |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 查找配色、排版和设计系统建议。 |

### 开发工具

| 项目 | 适用任务 |
|---|---|
| [EasyEDA API](https://github.com/easyeda/easyeda-api-skill) | 查阅嘉立创 EDA 专业版 API 与扩展开发示例。 |

## 收录与许可

第三方条目链接至作者维护的仓库。使用、修改或分发前请查看各项目及其字体、素材的许可。目录未统一授予这些项目的使用权。

更新条目时同步修改 [registry.json](registry.json) 和两个语言版本的首页，运行 `python scripts/check.py` 检查目录与子模块。
