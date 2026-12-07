# XVSVT-Clash-Rules

个人维护的 mihomo 规则集仓库。每个规则集可以同步上游、在上游基础上自定义增删条目，由 GitHub Actions 每日自动重建，产出 mihomo 的 `.mrs` 规则集（同时保留文本 `.list`）。

## 产物

构建产物发布在 `meta` 分支，布局与 bett-rules 一致：

| 类型 | 路径 |
| --- | --- |
| 域名集 | `geo/geosite/<name>.mrs`、`geo/geosite/<name>.list` |
| IP 集 | `geo/geoip/<name>.mrs`、`geo/geoip/<name>.list` |
| 复合集（classical） | `classical/<name>.list`（无 mrs，见下） |

在 mihomo 配置里引用（以 `meta-extra` 为例）：

```yaml
rule-providers:
  meta-extra:
    type: http
    behavior: domain
    format: mrs
    url: "https://raw.githubusercontent.com/XVSVTsama/XVSVT-Clash-Rules/meta/geo/geosite/meta-extra.mrs"
    path: ./ruleset/meta-extra.mrs
    interval: 86400
```

## 规则集清单

共 48 个集，与 [XVSVT-Clash-Config](https://github.com/XVSVTsama/XVSVT-Clash-Config) 的 rule-providers 一一对应。

| 集 | 类型 | 说明 |
|---|---|---|
| `abema` | domain | 同步 bett-rules abema |
| `ai-extra_ip` | ipcidr | 配置仓 🤖 AI大模型 组的直写 IP 段补充（Anthropic 等），无上游 |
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
| `dc1_mia` | classical | TGDC 实验分流：Telegram DC1/DC3（Miami）CIDR，配置仓独有，自维护 |
| `dc24_ams` | classical | TGDC 实验分流：Telegram DC2/DC4（Amsterdam）CIDR，配置仓独有，自维护 |
| `dc5_sin` | classical | TGDC 实验分流：Telegram DC5（Singapore）CIDR，配置仓独有，自维护 |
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

## 规则集的组织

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
- classical 集：一行一条不带目标的完整规则，如 `PROCESS-NAME,com.example.app`。进程名这类规则只能用 classical 表达（mrs 只有 domain / ipcidr 两种），故这类集只产出 `.list` 文本、没有 `.mrs`；条目保持写入顺序，不排序、不剪枝。引用时 provider 写 `behavior: classical`、`format: text`
- 上游文件支持 `.mrs`、`.yaml`（payload 形式）与 `.txt`/`.list` 文本；文本里的 `DOMAIN-SUFFIX,`、`DOMAIN,`、`IP-CIDR,` 行会被转成对应条目。`DOMAIN-KEYWORD`、正则类条目无法进入 mrs，构建会直接报错

构建顺序：合并全部上游与 `entries.txt` → 减 `remove.txt` → 加 `add.txt` → 去重，并去掉被 `+.` 父域名覆盖的冗余条目 → 排序产出。

## 构建

- 自动：GitHub Actions 每日 06:30（UTC+8）定时构建，推送 `main`（改 README 除外）或手动触发也会构建，结果强推到 `meta` 分支
- 本地：需要官方 mihomo 二进制做 mrs 编解码

```bash
pip install pyyaml
MIHOMO_BIN=/path/to/mihomo python3 tools/build.py --out out
```

## 致谢

流水线形态参考了 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) 与 [appshubcc/bett-rules](https://github.com/appshubcc/bett-rules) 的「上游同步 + 增删名单 + 产物分支」做法；mrs 编解码由 [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo) 官方内核的 `convert-ruleset` 完成。各规则集的上游来源见各自 `meta.yaml`。
