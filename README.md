# Stillframe VR wiki

EE 496 Project 2 (System Synthesis) design wiki: https://wx83.github.io/stillframe-vr-wiki/

## 怎么更新网站

1. 改 `Source/` 里的文件（见下表），然后 commit + push 到 `main`。
2. GitHub Actions 自动 build 并部署，约 1–2 分钟后网站更新。进度看仓库的 **Actions** 标签页。

```bash
cd /gpfs/projects/shlneuroai/weihanx/Stillframe_VR_Wiki
git add -A && git commit -m "Update wiki" && git push
```

| 要改的 | 文件 |
|---|---|
| 页面文字和表格 | `Source/<page>.md`（Markdown） |
| 图（WBS、Gantt、需求树、Pugh、FMEA…）的数据 | `Source/figures.py`，每张图一个函数，数据在函数开头 |
| 架构图 | `Source/architecture.dot`（Graphviz，CI 里自动渲染） |
| 页面标题、侧边栏顺序、首页封面 | `Source/build.py` 的 `PAGES` / `COVER` |
| 样式、logo、草图、CONOPS 交互面板 | `Source/assets/` |

| 页面 | 文件 | 作业条目 |
|---|---|---|
| Project background | background.md | (a) |
| Team profiles | team.md | (b) |
| Team charter | charter.md | (c) |
| Project plan | plan.md | (d) |
| Stakeholder analysis | stakeholders.md | (e) |
| Requirements | req.md | (f) |
| Concept & CONOPS | conops.md | (g) |
| Pugh matrix & utility analysis | trade.md | (h) |
| System design | design.md | (i) |
| Test plan | test.md | (j) |
| Failure modes & mitigation | risks.md | (k) |
| Real-world constraints | constraints.md | (l) |
| Engineering standards | standards.md | (m) |

本地预览（可选，在 Tillicum 上）：
```bash
/gpfs/projects/shlneuroai/weihanx/NPR_Milestone_Kit/.venv/bin/python Source/build.py   # 输出在 Source/site/dist/
```
