# Getting started

[简体中文](../zh-CN/getting-started.md) · [Repository](../../README.md)

Niltavi needs Obsidian 1.15.0 or later.

## Install

In Obsidian, open **Settings → Appearance**, select **Manage** next to **Themes**, search for **Niltavi**, and select **Install and use**. You can also see it in the [theme directory](https://community.obsidian.md/themes/niltavi).

To install by hand, download `theme.css` and `manifest.json` from the [latest release](https://github.com/niltavi/niltavi-obsidian-theme/releases/latest) and put them in `.obsidian/themes/Niltavi/` in your vault. Open **Settings → Appearance** and choose **Niltavi** under **Themes**.

## Light and dark

The theme follows **Settings → Appearance → Base color scheme**. Choose **Adapt to system** to switch with your computer.

## Build from source

With Node.js 24, run `npm ci` and `npm run build`. To build and copy the theme into a vault in one step, run `npm run install-theme -- /path/to/vault`, then choose **Reload themes** in **Settings → Appearance**.
