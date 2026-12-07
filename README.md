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
| 复合集（classical） | `classical/<name>.list`、`classical/<name>.yaml`（无 mrs，见下） |

每个集同时产出 text（`.list`）、yaml（payload 形式）与 mrs 三种格式（classical 集无 mrs）；XVSVT-Clash-Config 只引用 mrs。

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

共 48 个集，与 [XVSVT-Clash-Config](https://github.com/XVSVTsama/XVSVT-Clash-Config) 的 rule-providers 一一对应。

| 集 | 类型 | 说明 |
|---|---|---|
| `abema` | domain | 同步 bett-rules abema |
| `ai_ip` | ipcidr | 配置仓 🤖 AI大模型 组的直写 IP 段补充（Anthropic 等），无上游 |
| `ai` | domain | 同步 bett-rules category-ai-!cn，叠加自维护补充条目（原 ai-extra） |
| `apple-cn` | domain | 同步 DustinWin apple-cn |
| `apple` | domain | 同步 bett-rules apple |
| `apple_ip` | ipcidr | 同步 bett-rules geoip apple |
| `bahamut` | domain | 同步 bett-rules bahamut |
| `biliintl` | domain | 同步 bett-rules biliintl |
| `category-ip-geo-detect` | domain | 同步 bett-rules category-ip-geo-detect |
| `category-speedtest` | domain | 同步 bett-rules category-speedtest |
| `category-speedtest@cn` | domain | 同步 bett-rules category-speedtest@cn |
| `cn-additional` | domain | 同步 353355 cn-additional-list |
| `connectcheck` | domain | 同步 bett-rules connectivity-check |
| `dc1_mia` | ipcidr | TGDC 实验分流：Telegram DC1/DC3（Miami）CIDR，配置仓独有，自维护 |
| `dc24_ams` | ipcidr | TGDC 实验分流：Telegram DC2/DC4（Amsterdam）CIDR，配置仓独有，自维护 |
| `dc5_sin` | ipcidr | TGDC 实验分流：Telegram DC5（Singapore）CIDR，配置仓独有，自维护 |
| `discord` | domain | 同步 bett-rules discord |
| `douyin` | domain | 同步 bett-rules douyin |
| `echs_direct_ip` | ipcidr | 同步 echs-top direct ip |
| `ehentai` | domain | 同步 bett-rules ehentai |
| `fakeip-filter_domain` | domain | 同步 DustinWin fakeip-filter |
| `finance` | domain | 金融支付合并集：同步 bett-rules category-cryptocurrency/mastercard/paypal/stripe/visa/wise 并去重 |
| `games-cn` | domain | 同步 DustinWin games-cn |
| `games` | domain | 同步 DustinWin games |
| `geolocation-cn` | domain | 同步 bett-rules geolocation-cn |
| `google` | domain | Google 合并集：同步 bett-rules google/google-gemini 与 DustinWin google-cn 并去重 |
| `googlefcm` | domain | 同步 bett-rules googlefcm |
| `line` | domain | 同步 bett-rules line |
| `meta` | domain | 同步 bett-rules meta，叠加自维护补充条目（原 meta-extra） |
| `microsoft-cn` | domain | 同步 DustinWin microsoft-cn |
| `microsoft` | domain | 同步 bett-rules microsoft |
| `microsoft_ip` | ipcidr | 同步 bett-rules geoip microsoft |
| `netflix` | domain | 同步 bett-rules netflix |
| `patreon` | domain | 同步 bett-rules patreon |
| `pikpak` | domain | 同步 bett-rules pikpak |
| `pixiv` | domain | 同步 bett-rules pixiv |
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
  meta.yaml    必需：name、behavior(domain 或 ipcidr)、description、sources(上游地址列表，可为空)
  entries.txt  可选：本地基底条目（无上游的纯自维护集把条目写这里；有上游时与上游合并）
  add.txt      可选：在基底之上追加的条目
  remove.txt   可选：从基底中剔除的条目，须与基底条目逐字一致才生效
```

条目写法：

- domain 集：`+.example.com` 表示后缀匹配，`example.com` 表示全匹配，一行一条，`#` 开头为注释
- ipcidr 集：一行一个 CIDR，如 `1.2.3.0/24`
- classical 集：一行一条不带目标的完整规则，如 `PROCESS-NAME,com.example.app`。进程名这类规则只能用 classical 表达（mrs 只有 domain / ipcidr 两种），故这类集产出 `.list` 与 `.yaml`、没有 `.mrs`；条目保持写入顺序，不排序、不剪枝。引用时 provider 写 `behavior: classical`、`format: text`
- 上游文件支持 `.mrs`、`.yaml`（payload 形式）与 `.txt`/`.list` 文本；文本里的 `DOMAIN-SUFFIX,`、`DOMAIN,`、`IP-CIDR,` 行会被转成对应条目。`DOMAIN-KEYWORD`、正则类条目无法进入 mrs，构建会直接报错

构建顺序：合并全部上游与 `entries.txt` → 减 `remove.txt` → 加 `add.txt` → 去重，并去掉被 `+.` 父域名覆盖的冗余条目 → 排序产出。

<a id="ruleset-overlap"></a>

<br>

<h2 align="center">🧮 规则集重合关系（额外说明）</h2>

<br>

本小节不属于 YAML 或脚本单方面的说明：本仓库引用的规则集来自多个上游，彼此存在规则集与规则集之间的覆盖重合。下面按重合的集合分组，全部用韦恩图说明。

**1. 国内直连内部的来源重合**

```mermaid
venn-beta
  set G["geolocation-cn（bett-rules）"]
  set A["cn-additional（353355 国内补充）"]
  set S["apple-cn / microsoft-cn / games-cn（DustinWin 平台国内集）"]
  union G,A
  union G,S
```

`geolocation-cn` 与 `cn-additional` 有 2564 条完全重合、与 `games-cn` 有 310 条；`cn-additional` 与 `games-cn` 有 194 条；`apple-cn`、`microsoft-cn` 与其余三个各只有 1 条交集。五者同指 `DIRECT`，重合只增加体积，不改变结果。规则段里另有两条补充直连：`DOMAIN-SUFFIX,ac.cn`（中科院各所等 `*.ac.cn`）与 `DOMAIN-SUFFIX,xdf.cn`。

**2. 直连规则集与海外组规则集**

```mermaid
venn-beta
  set E["国内直连五件套"]
  set P["apple（bett-rules）"]
  set M["microsoft（bett-rules）"]
  union E,P
  union E,M
```

`apple` \/ `microsoft` 的国内部分落在 `apple-cn` \/ `microsoft-cn` 里，`rules` 把国内直连五件套排在海外组之前，重合部分先走 `DIRECT`；`games` 与 `games-cn` 同理。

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

`twitter-x-domain` 与 `twitter-x-ip` 分别承载域名与 IP 条目，均取自 bett-rules。此前另有 ipcidr 类型的 `twitter-x-ipcidr`：其前身是 classical 类型的聚合集，实际生效的是其中 8 条 IP 段；该集先后改用 MagicRule、bett-rules 的 geoip/twitter 数据，最终与 `twitter-x-ip` 指向同一文件、内容重复，现已移除，Twitter 的 IP 分流由 `twitter-x-ip` 承担。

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

流水线形态参考了 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) 与 [appshubcc/bett-rules](https://github.com/appshubcc/bett-rules) 的「上游同步 + 增删名单 + 产物分支」做法；mrs 编解码由 [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo) 官方内核的 `convert-ruleset` 完成。各规则集的上游来源见各自 `meta.yaml`。

### 规则集作者与原项目

以下名单自 XVSVT-Clash-Config 的致谢迁移而来：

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
