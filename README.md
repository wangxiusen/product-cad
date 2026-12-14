# Product CAD · 从一张产品图到分件实体

让能执行本地脚本的 AI 助手用 **Blender 核对外观**、用 **FreeCAD 建立可修改的零件**，再检查交给 SOLIDWORKS 的 STEP。从效果图转 CAD 时，助手默认会把外观、关键尺寸和分件建议放在一起，等你确认后再建实体。

[下载技能包](https://github.com/wangxiusen/product-cad/releases/latest/download/product-cad.zip)　·　[下载 ChatGPT 插件包](https://github.com/wangxiusen/product-cad/releases/latest/download/product-cad-chatgpt.zip)　·　[查看提示词](skills/product-cad/references/prompts.md)　·　[查看发布记录](https://github.com/wangxiusen/product-cad/releases)

> **第一次使用**　先让助手做下方的把手示例。能保存并重新读取文件后，再用自己的产品图开始。脚本在本地运行，图片和图纸不用提交到这个仓库。

## 选一个安装入口

| 使用环境 | 安装方法 | 怎么调用 |
| --- | --- | --- |
| Cursor | 运行下方命令，或解压 [技能包](https://github.com/wangxiusen/product-cad/releases/latest/download/product-cad.zip) 到项目的 `.agents/skills/` | 在 Agent 输入 `/` 搜索 `product-cad` |
| 本机 Codex | 运行下方命令，或将同一技能文件夹放在项目的 `.agents/skills/` | 输入 `$product-cad` 加需求 |
| ChatGPT 网页 | 如果网页有 **Plugins → Add ZIP file**，上传 [ChatGPT 插件包](https://github.com/wangxiusen/product-cad/releases/latest/download/product-cad-chatgpt.zip)。工作区可能要求管理员权限 | 在插件或技能列表选择 Product CAD |
| 豆包工作 PC 端 | [下载技能包](https://github.com/wangxiusen/product-cad/releases/latest/download/product-cad.zip) 并解压。在「插件·技能·伙伴 → 技能 → 添加 → 上传技能」选择含 SKILL.md 的 product-cad 文件夹 | 新工作任务输入 `/` 或 `@` 搜索 |
| WorkBuddy 桌面端 | 下载 [技能包](https://github.com/wangxiusen/product-cad/releases/latest/download/product-cad.zip)，在「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」选择 ZIP，在「已安装」确认启用 | 在本地任务点名使用 product-cad |

如果上传器要求压缩包打开后直接看到 `SKILL.md`，用 [平铺技能包](https://github.com/wangxiusen/product-cad/releases/latest/download/product-cad-skill.zip)。如果是 ChatGPT 的插件上传入口，请保留含 `plugin.json` 的插件包。GitHub 自动生成的 Source code 包包含整个仓库，适合查看源码。

**没有上传入口怎么办？** 普通豆包聊天、手机端或受限的 ChatGPT 工作区可复制下面的提示词，配合 [工作流程](skills/product-cad/SKILL.md) 使用。仅聊天的环境可以做分件分析、写脚本和检查清单，能否生成实际文件取决于运行环境。安装技能不会自动连接你的电脑。

### Cursor 或 Codex 一条命令

使用带有 `gh skill install` 的 [GitHub CLI](https://cli.github.com/manual/gh_skill_install) 并完成登录。在终端按需要任选一条。

```bash
gh skill install wangxiusen/product-cad product-cad --agent cursor --scope user
```

```bash
gh skill install wangxiusen/product-cad product-cad --agent codex --scope user
```

只想在当前 Git 项目使用时，切到项目目录，将 `--scope user` 改成 `--scope project`。如果两个客户端已经能看到同一份技能，安装一次即可。若没有 gh 命令，手动安装后确认路径为 `.agents/skills/product-cad/SKILL.md`，同时保留同级的 agents、assets、references 和 scripts。重新打开对话查看。

参考官方说明 · [Cursor](https://cursor.com/docs/skills) · [Codex](https://developers.openai.com/codex/skills/) · [ChatGPT 插件](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [ChatGPT 技能](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [豆包工作](https://www.doubao.com/work/docs/zh-cn/articles/081010973544-skills) · [WorkBuddy](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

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

## 发布包

使用 Python 3 运行 `python3 tools/package.py`，在 dist 生成三个 ZIP 和 SHA256SUMS.txt。安装前可核对 [SHA-256 校验值](https://github.com/wangxiusen/product-cad/releases/latest/download/SHA256SUMS.txt)。ZIP 手动导入后，更新时请重新安装新版本。

[MIT 许可证](LICENSE) · Copyright © 2026 wangxiusen
