# Product CAD 2.0 · 多平台安装

## 一键在线安装

**推荐直接复制这段话给 AI。** 在支持联网、执行命令和写入用户目录的 Cursor、Claude Code 或 Codex 中发送即可。无需手动下载或解压。

```text
请从 https://github.com/wangxiusen/product-cad 在线安装或升级 product-cad。
自动识别当前 AI 客户端，只安装到它的用户级技能目录。
同版只核验。旧版先备份到技能目录外，再原位升级到最新正式版，验证失败就恢复。
遇到本地改动、版本锁定、来源不明或多份副本时先停下说明，不要覆盖或降级。
完成后告诉我客户端、安装路径、版本和验证结果。
```

识别和备份由执行提示词的助手完成。请它先用当前会话信息确认目标，无法识别时只问客户端名称。不要仅凭电脑上存在某个文件夹就给所有工具安装。网页聊天没有本机写入权限时，查看[网页和桌面工作平台](#网页和桌面工作平台)。

## 首次安装

使用已登录的 [GitHub CLI](https://cli.github.com/manual/gh_skill_install)。先用 `gh skill install --help` 检查命令是否可用。以下命令直接从 GitHub 获取技能，优先选最新发布版。`--scope user` 让当前用户在不同项目中都能使用。只选一条，已经用上方提示词完成安装就跳过。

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

其他客户端可替换 `--agent` 后的名称，见[目录对照表](#安装位置与验证)。若遇到 GitHub 匿名访问限额，先用 `gh auth status` 查看登录状态，未登录时执行 `gh auth login` 后重试。生图、文件执行权限、Blender 和 FreeCAD 取决于各自的运行环境。

## 已有旧版

**先检查，再决定是否升级。** 直接重复安装可能提示已存在。不要用 `--force` 跳过检查。以下步骤也供接到安装请求的 AI 执行。

1. **定位副本。** 看当前客户端实际加载的路径，区分用户目录和项目目录。Codex 同时检查 `~/.codex/skills/product-cad` 和 `~/.agents/skills/product-cad`。如果已有可用副本，沿用原位置。多份副本先列出路径。
2. **比对版本与改动。** 对照[最新正式版](https://github.com/wangxiusen/product-cad/releases/latest)，检查 `SKILL.md` 的版本、安装来源和该版文件。部分 V1 没有版本字段，可和原标签下的 `skills/product-cad/` 逐文件比对，忽略安装器写入的来源字段。只看同名文件夹无法确定版本。有改动、来源不明、版本已锁定或比发布版新时，保留现场并说明。相同且完整时直接验证。
3. **备份再升级。** 对已识别、无改动的旧版，将完整目录备份到所有技能搜索路径之外，标记版本与时间并核对副本。只更新当前客户端的这一份。手工安装的旧版可用原安装器把新版在线装到临时目录，核对后替换原目录。保留备份，避免新旧文件混用。
4. **验证并报告。** 检查下文的模块和实际加载结果。替换失败或文件验证不通过，恢复备份并复查。无法核实客户端加载时，明确标为待验证，记录备份位置。

**通过 gh 从 GitHub 安装的副本**可先预览可用更新。将下面的目录换成实际的用户级技能父目录。这里以 Claude Code 为例。

```sh
gh skill update product-cad --dir "$HOME/.claude/skills" --dry-run
```

已完成备份、来源与版本核对后再执行更新。

```sh
gh skill update product-cad --dir "$HOME/.claude/skills"
```

[gh skill update](https://cli.github.com/manual/gh_skill_update) 默认跳过用 `--pin` 锁定的版本。上述命令不负责备份和回滚。若看到 `has no GitHub metadata`，即使末行显示 `All skills are up to date`，也要单独核对本机版本。可用页面开头的提示词处理。

## 多个客户端一起安装

仅在明确要给多个工具首次安装时使用。按需删减目标。若同一目录已被多个工具共用，只安装一次。

**macOS / Linux**

```sh
for app in cursor claude-code codex; do
  gh skill install wangxiusen/product-cad product-cad --agent "$app" --scope user || break
done
```

**Windows PowerShell**

```powershell
foreach ($app in 'cursor','claude-code','codex') {
    gh skill install wangxiusen/product-cad product-cad --agent $app --scope user
    if ($LASTEXITCODE -ne 0) { break }
}
```

已使用 Node 和 Vercel Skills CLI 的团队也可以选择下面这条用户级命令。参考 [Vercel 的 add 参数](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)与[客户端名称](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)。同一副本只用一种安装工具维护。

```sh
npx skills add wangxiusen/product-cad --skill product-cad -a cursor claude-code codex -g
```

## 安装位置与验证

下表为 macOS 隔离用户目录中 GitHub CLI 2.102.0 实测的父目录。目录下应有 `product-cad/SKILL.md` 和 `agents`、`assets`、`references`、`scripts`。检查 `metadata.version` 与目标版本是否一致，并确认 `references/multiview.md`、`scripts/check_step.py` 等文件可读。具体路径取决于客户端版本和环境变量。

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

使用支持 [Agent Skills](https://agentskills.io/specification) 的其他工具时，优先使用原生导入或其文档指定的目录。Kimi CLI 与新版 Kimi Code 的发现规则可能不同，另查 [Kimi Code](https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/customization/skills.md) 对应版本。

### 在客户端验证

新开对话，在 Claude Code 用 `/product-cad`，Codex 用 `$product-cad`，Cursor 在 Agent 里用 `/` 搜索。其他平台从技能列表选中。第一次可发下面这句话验证入口和模块。

> 用 product-cad，只检查本技能的版本及多视图模块。产品右侧有一个旋钮，背视时它应位于画面哪一侧？先不要生成图片。

期望能读取 2.0 的多视图规则，指出产品右侧对应背视画面左边，旋钮是否露出还取决于遮挡。测试建模时按 [README 的把手示例](README.md#试一次改尺寸) 另测。看不到技能时依次查目录是否多嵌套一层、完整文件、重名副本、当前项目及工作区权限。

## 网页和桌面工作平台

仅在平台要求上传文件时使用[发布页附件](https://github.com/wangxiusen/product-cad/releases/latest)。按界面选择标准包、根目录含 SKILL.md 的 product-cad-skill.zip 或插件包。网页端的版本更新按该平台的权限与流程办理。

- **[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)**。开启所需代码执行和文件创建权限后，在 Plugins → Add → Upload plugin 上传 product-cad.zip。旧界面在 Customize → Skills 里上传。按[官方打包示例](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)保留顶层技能文件夹。Claude Code 的本机安装不会替你上传到网页。
- **[ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)**。网页 Plugins → Add ZIP file 上传 product-cad-chatgpt.zip，该包有 plugin.json 和 skills/product-cad/。如果是[独立技能上传](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)，走 Plugins → Skills → Add，按入口的文件要求选技能包。入口、审核和权限依工作区而定。
- **[Kimi 和 Kimi Work](https://www.kimi.com/features/skills)**。已公开的版本可发送 GitHub 技能链接请求安装。桌面端可导入本地 ZIP。多文件技能优先用完整包。
- **[豆包工作](https://www.feishu.cn/content/article/7677519271848610746)**。侧栏「技能·连接器·伙伴 → 技能」导入本地技能文件，按客户端提示选择文件类型。普通豆包聊天与企业工作入口能力可能不同。
- **[WorkBuddy](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)**。进入「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」选择本地技能包。可选用[项目目录](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Project)中的 .codebuddy/skills/product-cad/。自建包优先走上传入口。
- **[TRAE 中国版](https://docs.trae.cn/ide_skills?lang=zh)**。设置中的技能创建入口也接受含 SKILL.md 的 ZIP。导入后检查脚本和模块是否保留。
