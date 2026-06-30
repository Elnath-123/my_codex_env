# Codex 论文环境迁移包

生成日期：2026-06-30

这个包用于把当前机器上的论文研究工作区和 Codex 可迁移配置搬到另一台机器。

## 包含内容

- `paper_workspace/`：来自 `/Users/lirongqing.8/Documents/paper` 的论文资料、笔记、调研库和项目内 skills。
- `codex_home/skills/`：当前 `~/.codex/skills`，包含自定义 skill。
- `codex_home/config.toml`：Codex 主配置。
- `codex_home/rules/`：Codex rules。
- `codex_home/plugins/cache/`：已安装插件的定义缓存。
- `codex_home/vendor_imports/`：skills/vendor 缓存。
- `codex_home/cache/remote_plugin_catalog/`：插件目录缓存。
- `codex_home/computer-use/config.json`：Computer Use 的界面配置。
- `manifests/`：文件清单和大小统计。

## 默认排除内容

为了避免把凭据和隐私会话带到迁移包里，以下内容没有打包：

- `~/.codex/auth.json`
- `~/.codex/history.jsonl`
- `~/.codex/sessions/` 和 `~/.codex/archived_sessions/`
- `~/.codex/log/`
- `~/.codex/*.sqlite*`
- `~/.codex/.tmp/`
- `~/.codex/plugins/.plugin-appserver/`
- `~/.codex/computer-use/Codex Computer Use.app/`
- 论文工作区里的 `.git/` 和 `.DS_Store`

迁移后需要在新机器重新登录 Codex，或重新配置 API key。

## 恢复方法

在新机器上解压后，进入解压目录运行：

```bash
./restore.sh
```

默认会恢复到：

- 论文工作区：`~/Documents/paper`
- Codex 配置：`~/.codex`

如果论文目录想放到其他位置，可以传第一个参数：

```bash
./restore.sh /path/to/paper
```

恢复后请检查 `~/.codex/config.toml` 中的本机路径，尤其是 `/Users/lirongqing.8/...`、`/Applications/Codex.app/...` 这类路径。如果新机器用户名或 Codex 安装路径不同，需要手动替换。

## 校验

清单文件：

- `manifests/package-file-list.txt`
- `manifests/package-du.txt`
- `manifests/excluded-sensitive-files.txt`

