# Product CAD 2.0 · 多平台安装

同一个技能目录用于各平台。只挑一种安装方式。**手头已有 V2 压缩包时，直接用本地包**。在线命令获取的是 GitHub 已公开的版本。可在安装后的 SKILL.md 顶部检查 metadata.version，V2 的值为 2.0.0。

## 快速选择

| 使用环境 | 优先入口 |
|---|---|
| Cursor、Claude Code、Codex 等本机开发工具 | 下方 GitHub CLI 的本地安装或仓库安装 |
| 要在几种开发工具上共用 | 批量命令，或使用已有的共享技能目录 |
| Claude 网页 | 上传 product-cad.zip，保留最外层的 product-cad 文件夹 |
| ChatGPT 网页 | 有插件导入权限时选 product-cad-chatgpt.zip |
| 要求解压后根层就是 SKILL.md 的上传器 | 选 product-cad-skill.zip |
| Kimi、豆包工作、WorkBuddy、TRAE | 见下方平台入口，优先保留整个技能目录 |

安装前检查来源、许可与脚本。若已有手动修改过的同名技能，先备份并核对安装位置，避免重复安装和直接覆盖。客户端原生生图、联网、文件执行权限及 Blender、FreeCAD 环境需要单独具备。安装本技能不会启用这些能力。

## 1. 有本地包，直接安装

运行 `gh skill install --help`，确认当前 [GitHub CLI](https://cli.github.com/manual/gh_skill_install) 有 `--from-local` 和计划使用的 `--agent`。解压 product-cad.zip，在能看到 `product-cad/SKILL.md` 的父目录执行。只选一条就能装到一个客户端。

```sh
gh skill install ./product-cad product-cad --from-local --agent cursor --scope user
gh skill install ./product-cad product-cad --from-local --agent claude-code --scope user
gh skill install ./product-cad product-cad --from-local --agent codex --scope user
```

**macOS / Linux 一次安装到多端**。下面示例选三个，按需删减目标。用此方式时跳过上面的单条安装。

```sh
for app in cursor claude-code codex; do
  gh skill install ./product-cad product-cad --from-local --agent "$app" --scope user || break
done
```

**Windows PowerShell 对应写法**

```powershell
foreach ($app in 'cursor','claude-code','codex') {
    gh skill install ./product-cad product-cad --from-local --agent $app --scope user
    if ($LASTEXITCODE -ne 0) { break }
}
```

`--scope user` 供同一用户跨项目使用。只给某个项目时，在目标 Git 仓库里用 `--scope project`，把来源改为解压目录的绝对路径。多个客户端可能共用同一个项目目录，已能读取时只装一次。保留原始解压目录便于追溯。

## 2. 直接从 GitHub 安装

确认[发布页](https://github.com/wangxiusen/product-cad/releases)上有你要的版本。使用已登录的 GitHub CLI，按实际目标选择一条。默认可能优先选择最近的发布标签，只有实际存在对应标签时才用 `--pin` 指定它。详见[安装与版本选择](https://cli.github.com/manual/gh_skill_install)。

```sh
gh skill install wangxiusen/product-cad product-cad --agent cursor --scope user
gh skill install wangxiusen/product-cad product-cad --agent claude-code --scope user
gh skill install wangxiusen/product-cad product-cad --agent codex --scope user
```

已在用 Node 和 Vercel Skills CLI 的团队，也可在可信项目中用一个命令选择多个目标。以下默认项目级安装，跨项目加 `-g`。运行前核对 npm 来源及安装提示。参考 [Vercel 的 add 参数](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)与[客户端名称](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)。

```sh
npx skills add wangxiusen/product-cad --skill product-cad -a cursor claude-code codex
```

## 3. 安装位置与验证

下表为 macOS 隔离用户目录中 GitHub CLI 2.102.0 安装本地技能时观察到的父目录。目录下应有 `product-cad/SKILL.md` 及其 agents、assets、references、scripts。不同版本或环境变量可能影响路径，以实际安装输出和客户端发现结果为准。CLI 写入成功不代表所有客户端已能执行建模。

| 工具 | gh 的 --agent 值 | 用户级父目录 |
|---|---|---|
| [Cursor](https://cursor.com/docs/skills) | cursor | ~/.cursor/skills |
| [Claude Code](https://code.claude.com/docs/en/skills) | claude-code | ~/.claude/skills |
| [Codex](https://developers.openai.com/codex/skills/) | codex | ~/.agents/skills |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | gemini-cli | ~/.gemini/skills |
| [GitHub Copilot](https://code.visualstudio.com/docs/agent-customization/agent-skills) | github-copilot | ~/.copilot/skills |
| [OpenCode](https://opencode.ai/docs/skills/) | opencode | ~/.config/opencode/skills |
| [TRAE](https://docs.trae.ai/ide/skills) | trae | ~/.trae/skills |
| [TRAE 中国版](https://docs.trae.cn/ide_skills?lang=zh) | trae-cn | ~/.trae-cn/skills |
| [Kimi CLI](https://moonshotai.github.io/kimi-cli/en/customization/skills.html) | kimi-cli | ~/.config/agents/skills |

使用支持 [Agent Skills](https://agentskills.io/specification) 的其他工具时，优先使用原生导入或其文档指定的目录。没有 gh 也能手工复制整个 product-cad 目录。Codex 已在 ~/.codex/skills 有同名可用副本时先核对，勿在 ~/.agents/skills 重复添加。Kimi CLI 与新版 Kimi Code 的发现规则可能不同，另查 [Kimi Code](https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/customization/skills.md) 对应版本。

## 4. 网页和桌面工作平台

- **[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)**。开启所需代码执行和文件创建权限后，在 Plugins → Add → Upload plugin 上传 product-cad.zip。旧界面在 Customize → Skills 里上传。按[官方打包示例](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)保留顶层技能文件夹。Claude Code 的本机安装不会替你上传到网页。
- **[ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)**。网页 Plugins → Add ZIP file 上传 product-cad-chatgpt.zip，该包有 plugin.json 和 skills/product-cad/。如果是[独立技能上传](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)，走 Plugins → Skills → Add，按入口的文件要求选技能包。入口、审核和权限依工作区而定。
- **[Kimi 和 Kimi Work](https://www.kimi.com/features/skills)**。已公开的版本可发送 GitHub 技能链接请求安装。桌面端可导入本地 ZIP。多文件技能优先用完整包。
- **[豆包工作](https://www.feishu.cn/content/article/7677519271848610746)**。侧栏「技能·连接器·伙伴 → 技能」导入本地技能文件，按客户端提示选择文件类型。普通豆包聊天与企业工作入口能力可能不同。
- **[WorkBuddy](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)**。进入「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」选择本地技能包。可选用[项目目录](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Project)中的 .codebuddy/skills/product-cad/。自建包优先走上传入口。
- **[TRAE 中国版](https://docs.trae.cn/ide_skills?lang=zh)**。设置中的技能创建入口也接受含 SKILL.md 的 ZIP。导入后检查脚本和模块是否保留。

## 5. 验收和更新

新开对话，在 Claude Code 用 `/product-cad`，Codex 用 `$product-cad`，Cursor 在 Agent 里用 `/` 搜索。其他平台从技能列表选中。第一次可发下面这句话验证入口和模块。

> 用 product-cad，只检查本技能的版本及多视图模块。产品右侧有一个旋钮，背视时它应位于画面哪一侧？先不要生成图片。

期望能读取 2.0 的多视图规则，指出产品右侧对应背视画面左边，旋钮是否露出还取决于遮挡。测试建模时按 [README 的把手示例](README.md#试一次改尺寸) 另测。看不到技能时依次查目录是否多嵌套一层、完整文件、重名副本、当前项目及工作区权限。

用 gh 安装的版本可查 `gh skill list` 和[更新命令](https://cli.github.com/manual/gh_skill_update)。本地包需先取得新版，手工或网页导入的副本应按该客户端流程重新导入。不要混用多种安装器覆盖同一份技能。
