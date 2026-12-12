# 开始使用

[English](../en/getting-started.md) · [仓库](README.md)

Niltavi 需要 Obsidian 1.15.0 或更高版本。

## 安装

在 Obsidian 里打开**设置 → 外观**，点**主题**旁的**管理**，搜索 **Niltavi**，点**安装并使用**。也可以在[主题目录](https://community.obsidian.md/themes/niltavi)里查看。

手动安装：从[最新发布](https://github.com/niltavi/niltavi-obsidian-theme/releases/latest)下载 `theme.css` 和 `manifest.json`，放进库里的 `.obsidian/themes/Niltavi/`。打开**设置 → 外观**，在**主题**里选择 **Niltavi**。

## 浅色与深色

主题跟随**设置 → 外观 → 基础颜色**。选择**跟随系统**，就会随电脑切换。

## 从源码构建

使用 Node.js 24，运行 `npm ci` 和 `npm run build`。要构建并直接复制到某个库，运行 `npm run install-theme -- /path/to/vault`，然后在**设置 → 外观**里点击**重新加载主题**。
