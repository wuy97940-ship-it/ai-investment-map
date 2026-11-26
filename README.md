# AI 投资地图 · AI Investment Map

用 **GitHub 星标热度** 观察开源 AI 的价值迁移，并把观察落到投资视角。数据快照随脚本更新，历史留存于 `data/`。

> 口径先行：星标热度 ≠ 收入 ≠ 好投资。本仓库只回答一个问题——**开源世界的注意力正在往哪个层流动**。所有涉及上市公司的内容均为公开业务映射举例，不构成任何投资建议。

---

## 一、热度快照（2026-11-26）

数据源：GitHub REST API，按 `月均星标 = stars / 创建至快照日自然月数` 降序。

| 仓库 | 星标 | 创建时间 | 月均星标 | 分层 |
|---|---:|---|---:|---|
| [obra/superpowers](https://github.com/obra/superpowers) | 327,172 | 2025-10 | **24,057** | 技能/Agent原生层 |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 73,607 | 2026-04 | **10,083** | 技能/Agent原生层 |
| [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 66,145 | 2026-03 | **7,691** | 技能/Agent原生层 |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 75,533 | 2026-01 | **7,479** | 技能/Agent原生层 |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 210,634 | 2024-04 | 6,708 | Agent基础设施层 |
| [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | 24,037 | 2026-05 | 3,588 | 技能/Agent原生层 |
| [sansan0/TrendRadar](https://github.com/sansan0/TrendRadar) | 63,895 | 2025-04 | 3,363 | 应用层（舆情监控） |
| [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | 71,493 | 2024-07 | 2,553 | 模型层（开源小模型） |
| [cursor/plugins](https://github.com/cursor/plugins) | 19,699 | 2026-01 | 1,950 | 技能层（平台规范） |
| [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | 78,802 | 2022-07 | 1,545 | 应用层 |
| [newsnext/newsnow](https://github.com/newsnext/newsnow) | 22,587 | 2024-09 | 866 | 应用层（新闻聚合） |

**这张表只说一件事**：热度动能最快的一档（月均 7k~24k 星）清一色是 2025 年 10 月之后创建的「技能/Agent 原生层」仓库——教编码 Agent 做图表、做研究、做红队、把旧软件 CLI 化。基础层的爬虫/知识基建（firecrawl）依然庞大但增速放缓，纯模型层（minimind）热度平稳。

## 二、价值迁移地图

```
  2023-2024 的故事              2026 正在发生的故事
  ┌──────────────┐             ┌──────────────┐
  │   模型层      │             │   模型层      │  ← 开源追平，溢价收窄
  │  「谁的参数大」│   ──────▶   ├──────────────┤
  └──────────────┘             │ 技能/Agent层  │  ← 星标爆炸区，价值 capture 中
        算力 still wins         ├──────────────┤
  ┌──────────────┐             │  应用层       │  ← 工具链成熟，创业门槛骤降
  │   算力层      │             ├──────────────┤
  │  「谁的卡多」  │             │   算力层      │  ← 推理需求仍在扩张（Jevons）
  └──────────────┘             └──────────────┘
```

三条推论（详细论证见配套文章）：

1. **技能层是新的入口**。superpowers 一个技能框架 13 个月 32.7 万星，说明用户要的不是「更强的模型」，而是「开箱即用的做法」。分发权从模型厂商移向技能/工作流作者。
2. **基础设施层吃体力钱**。firecrawl 们的价值稳定但增速让位——这是一个变得「正常」的市场，估值逻辑从梦想回归现金流。
3. **算力层吃 Jevons 红利**。技能层越繁荣，推理调用量越大。效率提升没有减少算力消耗，反而扩大了总盘子。

## 三、标的映射（举例，非推荐）

| 赛道 | 受益逻辑 | 公开市场映射（举例） |
|---|---|---|
| 推理算力 | 技能层繁荣→调用量扩张 | 英伟达（美）、台积电（美/台 ADR）、寒武纪（SH688256）、海光信息（SH688041） |
| 网络与光互连 | 推理集群规模扩张 | 中际旭创（SZ300308）、新易盛（SZ300502） |
| 存储瓶颈 | HBM 量价两端（华为自研 HBM 已入 ISSCC 2027 议程） | 长鑫科技（科创板）、兆易创新（SH603986） |
| Agent 应用/办公 | 技能层分发与商业化入口 | 金山办公（SH688111）、科大讯飞（SZ002230） |
| 闭源模型溢价 | 开源追平的压力测试 | 智谱（2513.HK）、MiniMax（H 股上市） |

⚠️ 映射 ≠ 推理链成立。每条映射的验证指标、风险与反例写在配套文章里；本表只负责「从现象到代码」的检索起点。

## 四、方法论与局限

- `月均星标` 便于横向比较，但对老仓库不公平（早期 GitHub 生态盘子小），跨代比较看**增速档位**而非绝对值。
- 快照为单时点数据，无去刷量机制；上榜仓库均为当日 GitHub Trending 或本人管线跟踪所得，存在幸存者偏差。
- 星标衡量的是开发者注意力，不是企业采购意愿——前者领先，但不保证兑现。

## 五、更新

```bash
pip install requests
python scripts/update_snapshot.py            # 拉取最新星标 → data/snapshot-<日期>.json 并追加 history.csv
```

本仓库每日北京时间 09:00 自动拉取快照并提交到 `data/`——历史曲线随时间自动生长，watch 本仓库即可跟踪开源 AI 热度迁移。快照由 `scripts/update_and_push.bat`（本机计划任务）驱动，`scripts/update_snapshot.py` 也可手动运行。

脚本只访问 `api.github.com`（协议/域名/IP 白名单校验），可选设置 `GITHUB_TOKEN` 环境变量提升限流配额。

## License

MIT
