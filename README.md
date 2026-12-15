# Product CAD 2.0 · 一句话开始产品设计

用一个 `product-cad` 入口完成产品设计、参考图复刻、Blender 建模、CAD 实体与开模前评审。可以从文字开始，也可以拿一张图、现有模型或上次通过的版本继续。目标明确时直达所需模块，目标不清时由助手推荐。

## 一键在线安装

**推荐直接复制这段话给 AI。** 在支持联网、执行命令和写入用户目录的 Cursor、Claude Code 或 Codex 中发送即可。无需手动下载或解压。

```text
请从 https://github.com/wangxiusen/product-cad 在线安装或升级 product-cad。
自动识别当前 AI 客户端，只安装到它的用户级技能目录。
同版只核验。旧版先备份到技能目录外，再原位升级到最新正式版，验证失败就恢复。
遇到本地改动、版本锁定、来源不明或多份副本时先停下说明，不要覆盖或降级。
完成后告诉我客户端、安装路径、版本和验证结果。
```

**首次安装也可以直接用终端。** 使用支持 [gh skill install](https://cli.github.com/manual/gh_skill_install) 的 GitHub CLI，按当前客户端复制一条命令。已有旧版请用上面的提示词或查看[升级说明](INSTALL.md#已有旧版)。

**Cursor**

```sh
gh skill install wangxiusen/product-cad product-cad --agent cursor --scope user
```

**Claude Code**

```sh
gh skill install wangxiusen/product-cad product-cad --agent claude-code --scope user
```

**Codex**

```sh
gh skill install wangxiusen/product-cad product-cad --agent codex --scope user
```

新开对话，在 Cursor 的 Agent 中用 `/` 搜索，在 Claude Code 输入 `/product-cad`，在 Codex 输入 `$product-cad`。

[其他平台与安装检查](INSTALL.md) · [提示词示例](skills/product-cad/references/prompts.md) · [主技能](skills/product-cad/SKILL.md) · [版本记录](https://github.com/wangxiusen/product-cad/releases)

## 第一次使用

> 用 product-cad 帮我设计一款桌面音箱，圆角机身，右侧只有一个旋钮。先给我一张设计主图，确认后再做 Blender 模型。

没有图片也能开始。方向明确时默认先做一张。选定方案后，可以要求补 AI 参考视图，或直接建模并用同一机位对照。用此前稿件继续时附上版本目录或已选稿，告诉助手哪一处需要改变。

| 选择 | 可以直接这样说 |
|---|---|
| A 创意主图 | 设计一个单手开合的桌面收纳盒，先看两种设计方向。 |
| B AI 多角度参考 | 以这张图为准，生成背面和右侧参考图，未知处标出来。 |
| C Blender 模型与同模视图 | 做可改材质和造型的三维模型，用同一个模型拍各个角度。 |
| D CAD 实体与图纸 | 按通过的方案做可改尺寸的实体、STEP 和图纸，剖切核对凹字。 |
| E 选材与工艺 | 比较打样与量产工艺，说明哪些标准还要核实。 |
| F 开模前评审 | 只读评审这份 STEP，把证据、风险和需工厂回复的事项写入需求书。 |
| G 全流程 | 从创意做到开模前评审，请在关键阶段让我确认。 |

不必记字母。AI 参考图用来选造型，严格的多视图从同一个模型渲染，工程投影取自确认的 CAD。旧版项目按原来的选项含义续做。

## 统一入口如何衔接

- [概念设计](skills/product-cad/references/concept.md)从用途提炼造型，配合[多视图](skills/product-cad/references/multiview.md)复用同一张主图。只有已启用相应工具的环境才可真正生图。无工具时交代未执行项，提供填好的提示词。
- [同模渲染](skills/product-cad/references/blender.md)和[工程检查](skills/product-cad/references/build-and-check.md)共用关键尺寸。默认先确认设计方向，转 CAD 前集中核对同模外观、尺寸和分件，进入完整评审前确认结构版。已确认部分直接复用。
- [项目记录](skills/product-cad/references/project.md)跟踪版本、固定特征、待定项和下一步。交接时可登记文件摘要，续做时检查主图和工程文件有无换版。
- [工艺与评审](skills/product-cad/references/production.md)按实际功能选择检查项。素面件不补标识，有电路板再核对安装空间。用[模厂评审模板](skills/product-cad/assets/review.md)写明图号、证据、风险和待回复项，正式开模由项目及工厂责任方确认。

## 试一次改尺寸

本地预览需要 [Blender](https://www.blender.org/download/)，生成和检查 CAD 需要 [FreeCAD](https://www.freecad.org/downloads.php) 及能加载 FreeCAD、Part、Sketcher 的 Python。按任务选择安装，技能包不附带这些软件。请先审阅代码，只在新工作目录中授权运行。内置脚本不需要云端密钥。

选中技能后发送以下内容。

> 用 product-cad 的把手模板，在新目录生成一件 U 形把手。先检查能否运行 Blender 和 FreeCAD。用默认尺寸生成后，把安装面到最外缘的距离从 44 改到 49 mm，另存第二版。两次都重新打开核对 XYZ，告诉我哪些步骤真的执行成功。缺少软件就给我本地运行办法。

| 版本 | X 外伸 | Y 厚度 | Z 高度 | 验证方法 |
| --- | ---: | ---: | ---: | --- |
| 首版 | 44 mm | 14 mm | 82 mm | 重新打开 .blend、.FCStd、.step 查看外廓 |
| 第二版 | 49 mm | 14 mm | 82 mm | 核对安装面 X=0 及未改的两轴 |

[共用参数](skills/product-cad/assets/handle/design.json) 控制两端重新生成。单独在 FreeCAD 编辑时，可在 H01 下展开 Profile 草图并调整 Reach。手工修改不会自动写回参数文件。技术细节见 [本地命令与 STEP 自检](skills/product-cad/references/build-and-check.md)。

## 换成自己的产品图

1. 上传主图，若有实测尺寸，注明左右、前后、上下及是否包含突出物。
2. 发送“按主图还原外观。用同一个 Blender 模型出原角度、侧面、顶部和灰模。标明估算尺寸和推定部位，给出分件建议。确认后做 FreeCAD 源文件、STEP 和图纸。”
3. 看完后可以回复“按 V2 转 CAD”，也可以说“只改顶部弧度，保留其他部分，给我同角度前后对比”。有多个方案时，请注明选哪版。

只需要 CAD 时，可直接指定已有模型或图纸。希望助手自行完成全部步骤时，可明确说“本次全程由你自检，效果图完成后直接转 CAD，无需等我确认”。

脚本提供一个可运行的把手示例和通用 STEP 检查工具。其他产品由助手依照图片与约束另写建模脚本。单张图无法唯一确定背面、内部结构或制造公差。需要原生 SOLIDWORKS 特征树时，请单独约定重建和实机验证。STEP 交付不代表已完成开模评审。

## 维护者打包

使用 Python 3 运行 `python3 tools/package.py`，在 dist 生成三个 ZIP 和 SHA256SUMS.txt。可核对 [SHA-256 校验值](https://github.com/wangxiusen/product-cad/releases/latest/download/SHA256SUMS.txt)。

[MIT 许可证](LICENSE) · Copyright © 2026 wangxiusen
