# ToolCollection 插件仓库

给 **AyuGram / exteraGram** 用的插件仓库（Git 仓库形式）。收录一个插件：

- **ToolCollection（实用功能）** — 转发增强（原版转发 / 无引用 / 静默 / 隐藏说明 / 编辑直发）、视频画质、滚动到媒体、相册批量下载等。

## 与原版的关系与声明

本仓库收录的是在**原版 ToolCollection 基础上做的二次开发版本**，说明如下：

- **保留原作者信息**：插件作者、`__id__` 等原始元信息**一律保持不变**，不改插件作者等信息，署名仍归原插件作者。
- **改动范围只有三类**，不做其他改动：
  1. **优化** —— 清理死代码与重复代码、结构收敛与重构，不改变原有行为；
  2. **增强** —— 既有功能的体验与可靠性完善；
  3. **新增功能** —— 原版没有的能力（如：原版转发 / 无引用转发 / 编辑直发 / 转发成功提示（Toast+震动）/ 提示与震动自测通道等）。
- **问题声明**：凡因本仓库的优化、增强或新增功能**引入的任何问题，与原插件作者没有任何关联**（原作者不承担）；这些问题**与仓库作者有关联**，由仓库作者负责跟进处理与修复（欢迎在 Issues 反馈）。若问题出现在原版已有功能、且与上述三类改动无关，请回原插件渠道反馈。

## 目录结构

```
.
├── extera-plugins.json              # 仓库索引（客户端靠它发现插件）
├── update_index.py                  # 重新生成索引的脚本
└── plugins/
    └── ToolCollection/
        └── ToolCollection.plugin    # 插件本体
```

## 用户怎么安装

1. AyuGram / exteraGram → **插件目录** → **添加仓库**，粘贴仓库地址：
   `https://github.com/769863269/ToolCollection-repo`
2. 首次安装需要在插件设置里允许 **「未知来源」**（Git 仓库安装都按未知来源处理），安装前会展示安全分析结果，确认后安装。
3. 也可以用分享链接一键添加：
   `https://t.me/exteraPluginRepo?git=https%3A%2F%2Fgithub.com%2F769863269%2FToolCollection-repo`

以后发新版本时，用户在插件目录里会直接看到「更新」提示，点一下就升级。

## 作者怎么发布 / 更新

**第一次发布**（把本目录变成你的 GitHub 仓库）：

```bash
git init
git add .
git commit -m "ToolCollection 2.2.1"
git branch -M main
git remote add origin https://github.com/769863269/ToolCollection-repo.git
git push -u origin main
```

（`update_index.py` 顶部的 `REPO_NAME / REPO_AUTHOR / REPO_HOME` 已填好并重新生成过索引，无需再改。）

**以后每次更新**（一键）：

```powershell
powershell -File .\发布更新.ps1
```

脚本自动完成：重跑 `update_index.py` → 按版本号提交 → 推送。

手动版（等价步骤）：

1. 替换 `plugins/ToolCollection/ToolCollection.plugin`（新版本插件）；
2. 把插件文件头部的 `__version__` 加一（例如 `2.2.1` → `2.2.2`）——**必须递增**，客户端按版本号判断有没有更新；
3. 重跑 `python update_index.py`（自动重算 sha256 / size / updated_at）；
4. `git add . && git commit -m "v2.2.2" && git push`。

## 注意事项

- **索引里的 sha256 / size 必须和插件文件完全一致**，改了文件必须重跑 `update_index.py` 再提交，否则客户端校验失败、拒绝安装。
- `extera-plugins.json` 不能超过 **1 MiB**（UTF-8 JSON）。
- 索引里 `id` 在仓库内必须唯一；**升级只改 `__version__`，绝不要改 `__id__`**（改了会被当成另一个插件，安装记录和设置全部丢失）。
- 插件文件不要超过 2 MB（当前约 313 KB）。
- 客户端会核对：索引里的 id / version 必须和插件文件头部的 `__id__` / `__version__` 一致。
- 如果想放进**已有的** GitHub 仓库（而不是单独建一个）：保持上面这个结构（`extera-plugins.json` 和 `plugins/` 在同一层目录），仓库地址用 `https://github.com/<用户>/<仓库>/tree/main/<那一层目录>` 这种指向子目录的写法。
- 另一种零成本方案：**Telegram 频道当仓库** —— 把 `.plugin` 文件作为文档发到公开频道（编辑帖子并替换文件即发布更新），分享 `https://t.me/exteraPluginRepo?c=<频道用户名>`。
