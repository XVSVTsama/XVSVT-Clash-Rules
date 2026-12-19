<h1 align="center">XVSVT-Clash-Rules</h1>

<p align="center">
  <strong>自用</strong> · 规则集合集 · 上游同步与自维护
</p>

<p align="center">
  <a href="https://github.com/XVSVTsama/XVSVT-Clash-Rules/commits/main"><img src="https://img.shields.io/github/last-commit/XVSVTsama/XVSVT-Clash-Rules?style=flat-square&label=Last%20Commit&color=informational" alt="Last Commit"></a>
  <a href="https://github.com/XVSVTsama/XVSVT-Clash-Rules"><img src="https://img.shields.io/github/repo-size/XVSVTsama/XVSVT-Clash-Rules?style=flat-square&label=Repo%20Size&color=informational" alt="Repo Size"></a>
  <a href="https://github.com/XVSVTsama/XVSVT-Clash-Rules/stargazers"><img src="https://img.shields.io/github/stars/XVSVTsama/XVSVT-Clash-Rules?style=flat-square&label=Stars&color=informational" alt="Stars"></a>
  <a href="https://github.com/XVSVTsama"><img src="https://img.shields.io/badge/XVSVTsama-Homepage-informational?style=flat-square" alt="Homepage"></a>
</p>

<p align="center">
  <a href="tools/build.py"><img src="https://img.shields.io/badge/Python-%E6%9E%84%E5%BB%BA%E8%84%9A%E6%9C%AC-yellow?style=flat-square&logo=python&logoColor=white" alt="Python"></a>
  <a href="https://github.com/XVSVTsama/XVSVT-Clash-Rules/actions/workflows/build.yml"><img src="https://img.shields.io/github/actions/workflow/status/XVSVTsama/XVSVT-Clash-Rules/build.yml?style=flat-square&label=Daily%20Build&color=informational" alt="Daily Build"></a>
</p>

<p align="center">
  <a href="#products">产物</a> ·
  <a href="#rulesets">规则集清单</a> ·
  <a href="#organization">规则集的组织</a> ·
  <a href="#ruleset-overlap">规则集重合关系</a> ·
  <a href="#build">构建</a> ·
  <a href="#acknowledgments">致谢</a> ·
  <a href="#star-history">Star History</a> ·
  <a href="#disclaimer">免责声明</a>
</p>

---

<a id="products"></a>

## 📦 产物

个人维护的 mihomo 规则集仓库。每个规则集可以同步上游、在上游基础上自定义增删条目，由 GitHub Actions 每日自动重建，产出 mihomo 的 `.mrs` 规则集（同时保留文本 `.list`）。

构建产物直接提交在 `main` 分支，布局与 bett-rules 一致：

| 类型 | 路径 |
|---|---|
| 域名集 | `geo/geosite/<name>.mrs`、`geo/geosite/<name>.list`、`geo/geosite/<name>.yaml` |
| IP 集 | `geo/geoip/<name>.mrs`、`geo/geoip/<name>.list`、`geo/geoip/<name>.yaml` |

每个集同时产出 text（`.list`）、yaml（payload 形式）与 mrs 三种格式；XVSVT-Clash-Config 只引用 mrs。

在 mihomo 配置里引用（以 `meta` 为例）：

```yaml
rule-providers:
  meta:
    type: http
    behavior: domain
    format: mrs
    url: "https://raw.githubusercontent.com/XVSVTsama/XVSVT-Clash-Rules/main/geo/geosite/meta.mrs"
    path: ./ruleset/meta.mrs
    interval: 86400
```

<a id="rulesets"></a>

## 🗂 规则集清单

共 52 个集：43 个写入 [XVSVT-Clash-Config](https://github.com/XVSVTsama/XVSVT-Clash-Config) 的 rule-providers，3 个 Telegram DC 与 6 个 AI 细分集由脚本按开关注入。

| 集 | 类型 | 说明 |
|---|---|---|
| `abema` | domain | 同步 bett-rules abema |
| `ai_ip` | ipcidr | 配置仓 🤖 AI大模型 组的直写 IP 段补充（Anthropic 等），无上游 |
| `ai` | domain | 同步 bett-rules category-ai-!cn，叠加自维护补充条目 |
| `ai_claude` | domain | AI细分：Anthropic / Claude，同步 bett-rules anthropic，叠加自维护补充并剔除共享遥测 |
| `ai_cn_overseas` | domain | AI细分：国产 AI 海外版，同步 bett-rules bytedance-ai-!cn，叠加自维护国产海外域名（不含编程平台） |
| `ai_coding` | domain | AI细分：AI 编程 / Agent 平台，同步 bett-rules cursor / windsurf，叠加自维护平台域名 |
| `ai_grok` | domain | AI细分：xAI / Grok，同步 bett-rules xai |
| `ai_openai` | domain | AI细分：OpenAI / ChatGPT，同步 bett-rules openai，剔除共享遥测域名 |
| `ai_perplexity` | domain | AI细分：Perplexity，同步 bett-rules perplexity |
| `apple` | domain | 同步 bett-rules apple |
| `apple_ip` | ipcidr | 同步 bett-rules geoip apple |
| `bahamut` | domain | 同步 bett-rules bahamut |
| `biliintl` | domain | 同步 bett-rules biliintl |
| `category-ip-geo-detect` | domain | 同步 bett-rules category-ip-geo-detect |
| `category-speedtest` | domain | 同步 bett-rules category-speedtest |
| `category-speedtest@cn` | domain | 同步 bett-rules category-speedtest@cn |
| `cn` | domain | 国内直连合并集：同步 bett-rules geolocation-cn、353355 cn-additional-list 与 DustinWin apple-cn/microsoft-cn/games-cn 并去重，叠加配置仓直连域名补充条目 |
| `connectcheck` | domain | 同步 bett-rules connectivity-check |
| `dc1_mia` | ipcidr | TGDC 实验分流：Telegram DC1/DC3（Miami）CIDR，配置仓独有，自维护 |
| `dc24_ams` | ipcidr | TGDC 实验分流：Telegram DC2/DC4（Amsterdam）CIDR，配置仓独有，自维护 |
| `dc5_sin` | ipcidr | TGDC 实验分流：Telegram DC5（Singapore）CIDR，配置仓独有，自维护 |
| `discord` | domain | 同步 bett-rules discord |
| `douyin` | domain | 同步 bett-rules douyin |
| `echs_direct_ip` | ipcidr | 同步 echs-top direct ip |
| `ehentai` | domain | 同步 bett-rules ehentai |
| `fakeip-filter_domain` | domain | 同步 DustinWin fakeip-filter |
| `fanqie_ip` | ipcidr | 番茄小说海外版广告 IP，配置仓 sub-rules/fanqie 迁移，自维护，无上游 |
| `fanqie` | domain | 番茄小说海外版广告域名，配置仓 sub-rules/fanqie 迁移，自维护，无上游 |
| `finance` | domain | 金融支付合并集：同步 bett-rules category-cryptocurrency/mastercard/paypal/stripe/visa/wise 并去重 |
| `games` | domain | 同步 DustinWin games |
| `google` | domain | Google 合并集：同步 bett-rules google/google-gemini 与 DustinWin google-cn 并去重 |
| `googlefcm` | domain | 同步 bett-rules googlefcm |
| `line` | domain | 同步 bett-rules line |
| `meta` | domain | 同步 bett-rules meta，叠加自维护补充条目 |
| `microsoft` | domain | 同步 bett-rules microsoft |
| `microsoft_ip` | ipcidr | 同步 bett-rules geoip microsoft |
| `netflix` | domain | 同步 bett-rules netflix |
| `patreon` | domain | 同步 bett-rules patreon |
| `pikpak` | domain | 同步 bett-rules pikpak |
| `pixiv` | domain | 同步 bett-rules pixiv，叠加自维护补充条目 |
| `private` | domain | 同步 bett-rules private |
| `private_ip` | ipcidr | 同步 bett-rules geoip private |
| `proxy@direct` | domain | 同步 echs-top proxy@direct |
| `reddit` | domain | 同步 bett-rules reddit |
| `spotify` | domain | 同步 bett-rules spotify |
| `steam` | domain | 同步 bett-rules steam |
| `steam_ip` | ipcidr | 同步 bett-rules geoip steam |
| `telegram_domain` | domain | 同步 bett-rules telegram |
| `telegramcidr` | ipcidr | 同步 reddishJade telegram@ip |
| `TikTok` | domain | 同步 DustinWin tiktok |
| `twitter-x-domain` | domain | 同步 bett-rules twitter |
| `twitter-x-ip` | ipcidr | 同步 bett-rules geoip twitter |

<a id="organization"></a>

## 🧩 规则集的组织

每个规则集是 `rules/` 下的一个目录：

```
rules/<name>/
  manifest.yaml  必需：name、behavior(domain 或 ipcidr)、description、sources(上游地址按格式分组：text / yaml / mrs 三个键，有哪种写哪种、没有的键不写；无上游写 sources: [])
  add.txt        可选：在上游之上追加的条目；无上游的纯自维护集把全部条目写这里
  remove.txt     可选：从上游中剔除的条目，须与上游条目逐字一致才生效
```

条目写法：

- domain 集：`+.example.com` 表示后缀匹配，`example.com` 表示全匹配，一行一条，`#` 开头为注释
- ipcidr 集：一行一个 CIDR，如 `1.2.3.0/24`
- 上游格式由 `sources` 的分组键显式声明，按声明解析、不猜后缀与内容：`mrs` 用内核解码，`yaml` 只认 payload 形式，`text` 逐行解析；文本里的 `DOMAIN-SUFFIX,`、`DOMAIN,`、`IP-CIDR,` 行会被转成对应条目。`DOMAIN-KEYWORD`、正则类条目无法进入 mrs，构建会直接报错

构建顺序：合并全部上游 → 减 `remove.txt` → 加 `add.txt` → 去重，并去掉被 `+.` 父域名覆盖的冗余条目 → 排序产出。

<a id="ruleset-overlap"></a>

<br>

<h2 align="center">🧮 规则集重合关系（额外说明）</h2>

<br>

本小节不属于 YAML 或脚本单方面的说明：本仓库引用的规则集来自多个上游，彼此存在规则集与规则集之间的覆盖重合。下面按重合的集合分组，全部用韦恩图说明。

**1. 国内直连内部的来源重合**

```mermaid
venn-beta
  set G["geolocation-cn（bett-rules）"]
  set A["cn-additional-list（353355 国内补充）"]
  set S["apple-cn / microsoft-cn / games-cn（DustinWin 平台国内集）"]
  union G,A
  union G,S
```

`cn` 集的五个上游来源彼此重合，构建时合并去重并剪掉被 `+.` 父域覆盖的条目，产物为单一国内直连集；配置仓的补充直连域名（`+.ac.cn`、`+.xdf.cn` 等）叠加在该集的自维护补充条目中。

**2. 直连规则集与海外组规则集**

```mermaid
venn-beta
  set E["cn（国内直连合并集）"]
  set P["apple（bett-rules）"]
  set M["microsoft（bett-rules）"]
  union E,P
  union E,M
```

`apple` \/ `microsoft` \/ `games` 的国内部分落在 `cn` 里，`rules` 把 `cn` 排在海外组之前，重合部分先走 `DIRECT`。

**3. 出海域名集的多个来源**

```mermaid
venn-beta
  set X["proxy（DustinWin 代理域名集）"]
  set G["gfw（GFW 域名集）"]
  set O["google（bett-rules Google 域名集）"]
  union X,G
  union X,O
  union G,O
```

`proxy`、`gfw` 同指 `🌍 PROXY`；`google`、`google-cn` 指向 `🔎 Google`，且这组规则排在 `🤖 AI大模型` 之前，因此 Google 域名不会被 `proxy`、`gfw` 抢先匹配。

**4. Twitter 的两套规则集**

```mermaid
venn-beta
  set D["twitter-x-domain（bett-rules）"]
  set I["twitter-x-ip（bett-rules）"]
```

`twitter-x-domain` 与 `twitter-x-ip` 分别承载域名与 IP 条目，均取自 bett-rules。

**5. AI 细分集与总集、平台集**

`ai` 与 `ai_ip` 保持 AI 总集兜底；`ai_openai` / `ai_claude` / `ai_grok` / `ai_perplexity` / `ai_coding` / `ai_cn_overseas` 是六个细分集，配置仓把它们的规则排在 `ai_ip` / `ai` 之前，命中的域名走各自策略组，未命中的仍落回总集。

`google` / `meta` / `microsoft` 在配置仓中仍排在 AI 规则之前：Gemini、Meta AI、Copilot 及 OpenAI Azure 资源等原本由平台组承接的域名保持原归属，不因 AI 细分而改变。`cn` 直连排在 AI 规则之前：`ai_cn_overseas` 只收国产海外版域名，与 `cn` 无交集，国内版 AI 继续直连。

> 以上重合关系按各规则集的覆盖范围与来源判断（依据取自 `mihomo.yaml` 的 `rules:` 引用与注释）。

---

<a id="build"></a>

## 🛠️ 构建

- 自动：GitHub Actions 每日 06:30（UTC+8）定时构建，推送 `main`（改 README 除外）或手动触发也会构建，结果提交回 `main` 分支
- 本地：需要官方 mihomo 二进制做 mrs 编解码

```bash
pip install pyyaml
MIHOMO_BIN=/path/to/mihomo python3 tools/build.py --out out
```

<a id="acknowledgments"></a>

<br>

<h2 align="center">🙏 致谢</h2>

<br>

本仓库的规则集同步自多个上游项目，构建流水线亦参考了同类项目的做法。以下列出本仓库同步或参考的相关项目；引用或参考不代表这些项目与本仓库存在合作或背书关系。具体资源请以各上游项目的说明和许可为准。

### 流水线与编解码

- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)
- [appshubcc/bett-rules](https://github.com/appshubcc/bett-rules)
- [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo)

流水线形态参考了 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) 与 [appshubcc/bett-rules](https://github.com/appshubcc/bett-rules) 的「上游同步 + 增删名单 + 产物分支」做法；mrs 编解码由 [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo) 官方内核的 `convert-ruleset` 完成。各规则集的上游来源见各自 `manifest.yaml`。

### 规则集作者与原项目

- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)
- [DustinWin/ruleset_geodata](https://github.com/DustinWin/ruleset_geodata)
- [echs-top/proxy](https://github.com/echs-top/proxy)
- [appshubcc/bett-rules](https://github.com/appshubcc/bett-rules)
- [reddishJade/private_proxy](https://github.com/reddishJade/private_proxy)
- [Accademia/Additional_Rule_For_Clash](https://github.com/Accademia/Additional_Rule_For_Clash)
- [Loyalsoldier/clash-rules](https://github.com/Loyalsoldier/clash-rules)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)（作者已在 [#1747](https://github.com/blackmatrix7/ios_rule_script/issues/1747) 宣布迁移，原仓库将于 2026 年底彻底停止自动更新；最后自动提交停在 2026-10-28）
- [magical404/MagicRule](https://github.com/magical404/MagicRule)（`ios_rule_script` 的接续仓库，随缘更新）
- [static-file-global.353355.xyz](https://static-file-global.353355.xyz/rules/cn-additional-list.mrs)

<a id="star-history"></a>

<br>

<h2 align="center">⭐ Star History</h2>

<br>

[![Star History Chart](https://api.star-history.com/svg?repos=XVSVTsama/XVSVT-Clash-Rules&type=Date)](https://star-history.com/#XVSVTsama/XVSVT-Clash-Rules&Date)

<a id="disclaimer"></a>

<br>

<h2 align="center">⚠️ 免责声明</h2>

<br>

1. 本仓库的规则集由上游同步与自维护条目自动构建，内容并非完美，也不一定适合所有环境。
2. 使用者应自行评估使用、修改或传播本仓库内容所涉及的风险，并遵守所在地区适用的法律法规。因使用本仓库内容产生的后果，由使用者自行承担。
