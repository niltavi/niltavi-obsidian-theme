# For agents

[English](../en/for-agents.md) · [仓库](README.md)

Niltavi 是一款 Obsidian 主题，把 [Niltavi UI](https://github.com/niltavi/niltavi-ui) 的 token 和组件形状用到应用上。Obsidian 从仓库根目录加载 `theme.css` 和 `manifest.json`；`theme.css` 由 `src/` 构建并提交到仓库。

## 代码

| 路径 | 用途 |
| --- | --- |
| `src/fonts.css` | DM Sans 的 `@font-face`；构建时把 `src/fonts/*.woff2` 嵌成 data URL |
| `src/tokens.css` | Niltavi 的颜色、圆角和动效，写成浅色和深色的 `--n-*` 变量 |
| `src/variables.css` | 把 Obsidian 自己的 CSS 变量映射到 token |
| `src/*.css` | 每个组件或界面一个文件，只写变量表达不了的部分 |
| `scripts/build.mjs` | 按顺序把各部分拼成 `theme.css` |
| `scripts/install.mjs` | 构建并复制到某个库 |
| `version-bump.mjs` | 把包版本写进 `manifest.json` 和 `versions.json` |
| `docs/assets/brand/` | 已确认的标志：原始印样，以及 `scripts/vectorize_logo.py` 描出的实心版和描边版 |
| `docs/assets/icon/` | 图标全套，由 `scripts/generate_icons.py` 从实心标志生成 |

## 修改主题

能用 `src/variables.css` 里的 Obsidian 变量解决，就不要新增选择器。颜色放在 `src/tokens.css`，取自 Niltavi UI。不要用 `!important` 和远程 URL；覆盖应用规则时对齐它的优先级，不要拔高。`scripts/build.mjs` 里各部分的顺序就是层叠顺序。

## 检查改动

运行 `npm run build` 和 `npm run lint`；linter 用的是 `stylelint-config-obsidianmd`，也就是 Obsidian 主题审核的规则，不能有 error。用 `npm run install-theme -- /path/to/vault` 安装，在浅色和深色下查看改动的界面。在临时笔记里测试，不要动用户自己的笔记。

## 发布

运行 `npm version <patch|minor|major>`，它会更新 `manifest.json`、`versions.json` 和 `theme.css`，然后把 tag 推到 GitHub。发布工作流会生成带 `theme.css` 和 `manifest.json` 的草稿 release。只有在对应的 Obsidian 版本上测试过，才提高 `minAppVersion`。

遵循共用的 [Niltavi Rules](https://github.com/niltavi/niltavi-rules#readme)；安装方式或行为有变化时，同时更新两份[开始使用](getting-started.md)。
