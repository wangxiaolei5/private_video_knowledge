# 视频创作知识库

## 换电脑后怎样下载

先安装 [Git](https://git-scm.com/downloads) 和 [Git LFS](https://git-lfs.com/)，再重新打开终端。输入 `git lfs version` 能看到版本号，就可以继续。登录时请使用有权访问本仓库的 GitHub 账号。

**《性命圭旨》影印本通过 Git LFS 保存。** 请用下面的命令克隆仓库。GitHub 的 **Download ZIP** 可能只包含指向原书的几行文字。

### 第一次下载

在准备存放项目的文件夹里打开终端。Windows 下可以在文件夹空白处右键，选择「在终端中打开」。

```sh
git lfs install
git clone https://github.com/wangxiaolei5/private_video_knowledge.git
cd private_video_knowledge
git lfs pull
```

### 已经用 Git 克隆过

在已有的项目根目录（能看到本说明和「创作知识库」的文件夹）打开终端，运行以下命令。

```sh
git lfs install
git pull --ff-only
git lfs pull
```

如果更新提示本地修改会被覆盖，先保存并备份自己的修改。若之前只下载过 ZIP，请另外找一个文件夹按「第一次下载」操作，保留原目录中的笔记。

## 打开知识库和影印本

1. 双击 `创作知识库/打开知识库.html`，用 Chrome 或 Edge 离线检索。也可以用 Obsidian 打开整个 `创作知识库` 文件夹。
2. 进入「道家原著」，搜索「性命圭旨 大道说」，点击「影印参照」查看对应书页。也可以直接打开 [《性命圭旨》一山房刻本影印 PDF](创作知识库/02%20原文与出处/道家原著/性命圭旨·一山房刻本影印.pdf)。
3. 完整的 PDF 约 **240 MiB，共 374 页**。如果文件只有几百字节、打开报错或显示 `version https://git-lfs.github.com/spec/v1`，请在项目根目录执行下面的命令补下载并校验。

```sh
git lfs install
git lfs pull
git lfs fsck
```

看到 `Git LFS fsck OK` 后，再打开 PDF 确认能翻页。知识库和「成片」目录各有一份相同的影印本，两个阅读入口都需要保留。

更多用法见 [知识库使用说明](创作知识库/00%20从这里开始.md)。视频、音频和本地配音模型需另行备份，换电脑前请从旧电脑单独复制。
