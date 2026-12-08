# creo-tyxwork

面向 PTC Creo Parametric 的 Codex Skill。支持从空白仿建、从空白按参考改款和在原件副本上改款。也可单独导出模型树、核对尺寸或检查再生。

## 安装和调用

1. 从仓库下载源码，或从 Releases 下载 `creo-tyxwork.zip`。
2. 把含有 `SKILL.md` 的 `creo-tyxwork` 目录放进本机 Codex 的技能目录。默认路径为 `~/.codex/skills/creo-tyxwork/`。
3. 在新聊天输入 `$creo-tyxwork`，附上 PRT、ASM、STEP、模型树或截图，并填写[任务输入模板](creo-tyxwork/templates/task-input.md)。

## 内容

- [Skill 主体](creo-tyxwork/SKILL.md)包含从读参考件到交付的工作顺序。
- [交付与验收模板](creo-tyxwork/templates/acceptance.md)记录关键特征、实测尺寸和下游再生结果。
- [三个案例](creo-tyxwork/references/cases.md)涵盖从空白仿建车壳、飞机改款及单段主翼改造。
- [Windows 操作说明](creo-tyxwork/references/creo-windows.md)包含模型树导出和比对脚本的用法。

实际生成和再生原生模型需要可用的 Creo 环境。TXT 比对脚本可独立运行，使用 Python 3.9 或更高版本。

