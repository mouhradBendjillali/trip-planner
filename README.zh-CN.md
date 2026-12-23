# trip-planner

[English](README.md) · [Français](README.fr.md) · [Español](README.es.md) · [日本語](README.ja.md) · **中文**

一套用于**从头到尾规划旅行**的智能体技能（skills），打包为 [Claude Code](https://claude.com/claude-code) 和 [Codex](https://developers.openai.com/codex) 插件：简短的需求问答、每一站合适的住宿、从你所在城市出发且符合你的出行习惯和工作时间的航班，以及一页包含预算和付款日程的旅行计划。

| 技能 | 功能 |
|---|---|
| [`trip-brief`](skills/trip-brief/) | 从这里开始。问答（出发城市、日期、预算、工作时间、住宿和航班偏好、资金安排），提出行程建议，然后调用下面两个技能并汇总成旅行页面。 |
| [`stay-search`](skills/stay-search/) | 在 Airbnb 和 Booking.com 上找住宿。先确认住宿类型（整套公寓、酒店、民宿或日式旅馆），了解各地对住宿天数的规定，与酒店进行比较，并说明取消政策和付款方式（现在付、稍后付或到店付）。 |
| [`flight-search`](skills/flight-search/) | 从你所在城市出发的航班：路线建议（多城市行程的方向、联程票还是单程组合）、按偏好筛选中转和红眼航班、核对工作时区、在 Kiwi 和 Google Flights 上搜索、建议何时预订，并提供降价提醒的价格追踪。 |
| [`monthly-mansion`](skills/monthly-mansion/) | 日本的月租公寓（マンスリーマンション）：读懂日文价目表，把每份报价换算成住宿总价。 |
| [`pet-travel`](skills/pet-travel/) | 带宠物旅行：依据官方来源的入境要求、带日期的准备时间表、航空公司宠物规定、可带宠物的住宿和总费用。 |

## 安装

**Claude Code**（插件）：

```
/plugin marketplace add mouhradBendjillali/trip-planner
/plugin install trip-planner@trip-planner
```

**Codex**（插件）：

```bash
codex plugin marketplace add mouhradBendjillali/trip-planner
```

然后运行 `codex`，打开 `/plugins` 并安装 `trip-planner`。新开一个会话即可使用这些技能。

**任何能读取 `SKILL.md` 文件夹的智能体**（手动复制）：

```bash
git clone https://github.com/mouhradBendjillali/trip-planner
cp -r trip-planner/skills/* ~/.claude/skills/   # Claude Code
cp -r trip-planner/skills/* ~/.agents/skills/   # Codex
```

需要 Playwright MCP 服务器；`flight-search` 还会用到 Kiwi.com 的 MCP 服务器（`https://mcp.kiwi.com`，无需密钥）。Airbnb MCP 服务器（[`@openbnb/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb)）为可选。各技能之间互相引用，请一起安装。

之后直接提问即可，例如 *“帮我规划3月从上海出发去日本6周，中等预算，我按伦敦时间远程工作”*，或者只问其中一部分：*“帮我在曼谷 Ari 找一套2月份的公寓，每月约1500欧元，要有书桌”*。如需直接调用技能：Claude Code 中用 `/trip-planner:trip-brief`，Codex 中用 `$trip-brief`。

## 语言

技能会用你提问时使用的语言回答。触发短语涵盖英语、法语、西班牙语、日语和中文；其他语言同样可用，智能体会根据语义来判断。欢迎贡献翻译和触发短语。

## 关于抓取

这些技能通过浏览器读取 Airbnb 和 Booking.com 的公开页面，仅限个人使用规模。Airbnb 的 `robots.txt` 禁止访问其搜索路径，技能会在越过该限制前先征求你的同意。它们从不预订、不联系房东，也不提交任何表单。

## 参与贡献

欢迎提交 issue 和 pull request。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)（英文）；安全问题请按 [SECURITY.md](SECURITY.md) 的方式报告。

## 许可证

MIT
