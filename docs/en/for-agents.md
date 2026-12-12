# For agents

[简体中文](../zh-CN/for-agents.md) · [Repository](../../README.md)

Niltavi is an Obsidian theme that applies the [Niltavi UI](https://github.com/niltavi/niltavi-ui) tokens and component shapes to the app. Obsidian loads `theme.css` and `manifest.json` from the repository root; `theme.css` is built from `src/` and committed.

## Code

| Path | Purpose |
| --- | --- |
| `src/fonts.css` | DM Sans `@font-face`; the build embeds `src/fonts/*.woff2` as a data URL |
| `src/tokens.css` | Niltavi colors, radii, and motion as `--n-*` variables for light and dark |
| `src/variables.css` | Obsidian's own CSS variables mapped to the tokens |
| `src/*.css` | One file per component or surface, for what variables cannot express |
| `scripts/build.mjs` | Joins the parts in order into `theme.css` |
| `scripts/install.mjs` | Builds and copies the theme into a vault |
| `version-bump.mjs` | Writes the package version to `manifest.json` and `versions.json` |
| `docs/assets/brand/` | The approved symbol: the original print, and the filled and outline tracings made by `scripts/vectorize_logo.py` |
| `docs/assets/icon/` | The icon set, generated from the filled symbol by `scripts/generate_icons.py` |

## Change the theme

Prefer an Obsidian variable in `src/variables.css` to a new selector. Keep colors in `src/tokens.css`, taken from Niltavi UI. Do not use `!important` or remote URLs, and match the specificity of the app rule you override instead of raising it. The order of parts in `scripts/build.mjs` is the cascade order.

## Check a change

Run `npm run build` and `npm run lint`; the linter uses `stylelint-config-obsidianmd`, the rules of Obsidian's theme review, and must report no errors. Install with `npm run install-theme -- /path/to/vault` and look at the changed surface in light and dark. Test in a throwaway note, not in the user's own notes.

## Release

Run `npm version <patch|minor|major>`, which updates `manifest.json`, `versions.json`, and `theme.css`, then push the tag to GitHub. The release workflow drafts a release with `theme.css` and `manifest.json` attached. Raise `minAppVersion` only after testing on that Obsidian version.

Follow the shared [Niltavi Rules](https://github.com/niltavi/niltavi-rules#readme), and update both [getting started](getting-started.md) guides when installation or behavior changes.
