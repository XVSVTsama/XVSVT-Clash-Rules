#!/usr/bin/env python3
"""逐集构建器：同步上游 → 减 remove.txt → 加 add.txt → 去冗余 → 产出 .list(text) / .yaml / .mrs 三种格式。

每个规则集是 rules/<name>/ 一个目录：
  manifest.yaml  name / behavior(domain|ipcidr) / description / sources(上游地址按格式分组：
                 text / yaml / mrs 三个键，有哪种写哪种、没有的键不写；无上游写 sources: [])
  add.txt        要追加的条目（无上游的纯自维护集把全部条目写这里）
  remove.txt     要剔除的条目（与上游条目逐字一致才生效）

条目写法（domain）：  +.example.com = 后缀匹配；example.com = 全匹配
条目写法（ipcidr）：  1.2.3.0/24 或 2001:db8::/32
上游格式由 sources 的分组键显式声明，按声明解析、不猜后缀与内容：mrs 用内核解码，
yaml 只认 payload 形式，text 逐行解析（DOMAIN-SUFFIX,、IP-CIDR, 等规则行会被转成
对应条目；DOMAIN-KEYWORD / 正则类条目无法进入 mrs，直接报错）。

产物布局与 bett-rules 的 meta 分支同构：
  out/geo/geosite/<name>.list + <name>.yaml + <name>.mrs   (domain)
  out/geo/geoip/<name>.list  + <name>.yaml  + <name>.mrs    (ipcidr)

mrs 的编解码一律调用官方 mihomo 的 convert-ruleset，不自造格式实现。
mihomo 二进制路径取环境变量 MIHOMO_BIN，缺省为 PATH 中的 mihomo。
"""
import argparse
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

import yaml

MIHOMO = os.environ.get("MIHOMO_BIN", "mihomo")


def fail(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def fetch(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "XVSVT-Clash-Rules/build"})
    for attempt, delay in enumerate((0, 5, 15, 45)):
        if delay:
            time.sleep(delay)
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                raise
            err = e
        except (urllib.error.URLError, OSError) as e:
            err = e
        if attempt == 3:
            raise err
        print(f"下载失败（第 {attempt + 1} 次）{url}: {err}，将重试", file=sys.stderr)
    with open(dest, "wb") as f:
        f.write(data)


def convert(behavior, src_format, src, dst):
    r = subprocess.run(
        [MIHOMO, "convert-ruleset", behavior, src_format, src, dst],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        fail(f"convert-ruleset {behavior} {src_format} {src} 失败: {r.stderr.strip() or r.stdout.strip()}")


def parse_domain_line(line, origin):
    line = line.strip().strip("'\"")
    if not line or line.startswith("#"):
        return None
    if line.startswith("+."):
        return ("suffix", line[2:].lower())
    upper = line.upper()
    if upper.startswith("DOMAIN-SUFFIX,"):
        return ("suffix", line.split(",", 1)[1].strip().lower())
    if upper.startswith("DOMAIN,"):
        return ("full", line.split(",", 1)[1].strip().lower())
    if "," in line:
        fail(f"{origin}: 无法进入 domain mrs 的条目: {line}")
    return ("full", line.lower())


def parse_ipcidr_line(line, origin):
    line = line.strip().strip("'\"")
    if not line or line.startswith("#"):
        return None
    upper = line.upper()
    for prefix in ("IP-CIDR,", "IP-CIDR6,"):
        if upper.startswith(prefix):
            return line.split(",", 1)[1].strip()
    if "," in line:
        fail(f"{origin}: 无法进入 ipcidr mrs 的条目: {line}")
    return line


def parse_text_entries(text, behavior, origin):
    parse = {"domain": parse_domain_line, "ipcidr": parse_ipcidr_line}[behavior]
    out = []
    for line in text.splitlines():
        e = parse(line, origin)
        if e is not None:
            out.append(e)
    return out


def load_source(url, fmt, behavior, tmpdir, idx):
    name = url.split("?")[0].rstrip("/").split("/")[-1] or f"source{idx}"
    path = os.path.join(tmpdir, f"src{idx}_{name}")
    try:
        fetch(url, path)
    except Exception as e:  # noqa: BLE001
        fail(f"下载上游失败 {url}: {e}")
    if fmt == "mrs":
        txt = path + ".txt"
        convert(behavior, "mrs", path, txt)
        with open(txt, encoding="utf-8") as f:
            return parse_text_entries(f.read(), behavior, url)
    with open(path, encoding="utf-8", errors="replace") as f:
        content = f.read()
    if fmt == "yaml":
        if "payload:" not in content:
            fail(f"{url}: 声明为 yaml 的上游不含 payload:")
        try:
            data = yaml.safe_load(content)
            payload = (data or {}).get("payload") or []
        except yaml.YAMLError:
            payload = []
            for line in content.splitlines():
                s = line.strip()
                if s.startswith("- "):
                    payload.append(s[2:])
        return parse_text_entries("\n".join(str(p) for p in payload), behavior, url)
    return parse_text_entries(content, behavior, url)


def load_local(path, behavior):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return parse_text_entries(f.read(), behavior, path)


def prune_domain(entries):
    """去掉被 +. 父域名覆盖的条目（与上游 findRedundantDomain 同义）。"""
    suffixes = {v for kind, v in entries if kind == "suffix"}
    kept = []
    for kind, v in entries:
        parts = v.split(".")
        covered = any(".".join(parts[i:]) in suffixes and ".".join(parts[i:]) != v
                      for i in range(1, len(parts)))
        if not covered:
            kept.append((kind, v))
    return kept


def render_domain(entries):
    lines = [f"+.{v}" if kind == "suffix" else v for kind, v in entries]
    return sorted(set(lines))


def render_ipcidr(entries):
    return sorted(set(entries))


def render_yaml(lines):
    return "payload:\n" + "".join(f"  - '{line}'\n" for line in lines)


def build_set(set_dir, out_dir, tmpdir):
    with open(os.path.join(set_dir, "manifest.yaml"), encoding="utf-8") as f:
        manifest = yaml.safe_load(f)
    name = manifest["name"]
    behavior = manifest["behavior"]
    if behavior not in ("domain", "ipcidr"):
        fail(f"{name}: behavior 只支持 domain / ipcidr，实际 {behavior}")

    sources = manifest.get("sources") or {}
    if not isinstance(sources, dict):
        fail(f"{name}: sources 须按格式分组（text / yaml / mrs），无上游写 sources: []")
    base = []
    idx = 0
    for fmt, urls in sources.items():
        if fmt not in ("text", "yaml", "mrs"):
            fail(f"{name}: sources 不支持的格式键 {fmt}（只支持 text / yaml / mrs）")
        if not isinstance(urls, list):
            fail(f"{name}: sources.{fmt} 须是地址列表")
        for url in urls:
            base.extend(load_source(url, fmt, behavior, tmpdir, idx))
            idx += 1
    base = list(dict.fromkeys(base))
    n_upstream = len(base)

    remove = set(load_local(os.path.join(set_dir, "remove.txt"), behavior))
    add = load_local(os.path.join(set_dir, "add.txt"), behavior)

    entries = [e for e in base if e not in remove]
    n_removed = n_upstream - len(entries)
    before_add = len(entries)
    entries.extend(add)
    entries = list(dict.fromkeys(entries))
    n_added = len(entries) - before_add

    if behavior == "domain":
        entries = prune_domain(entries)
        lines = render_domain(entries)
    else:
        lines = render_ipcidr(entries)
    if not lines:
        fail(f"{name}: 构建结果为空，拒绝产出")

    sub = "geosite" if behavior == "domain" else "geoip"
    dest_dir = os.path.join(out_dir, "geo", sub)
    os.makedirs(dest_dir, exist_ok=True)
    list_path = os.path.join(dest_dir, f"{name}.list")
    with open(list_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    with open(os.path.join(dest_dir, f"{name}.yaml"), "w", encoding="utf-8") as f:
        f.write(render_yaml(lines))
    convert(behavior, "text", list_path, os.path.join(dest_dir, f"{name}.mrs"))
    print(f"{name} ({behavior}): 基底 {n_upstream} 条，-{n_removed} +{n_added}，最终 {len(lines)} 条")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rules-dir", default="rules")
    ap.add_argument("--out", default="out")
    args = ap.parse_args()
    sets = sorted(
        d for d in os.listdir(args.rules_dir)
        if os.path.exists(os.path.join(args.rules_dir, d, "manifest.yaml"))
    )
    if not sets:
        fail(f"{args.rules_dir} 下没有任何规则集")
    with tempfile.TemporaryDirectory() as tmpdir:
        for d in sets:
            build_set(os.path.join(args.rules_dir, d), args.out, tmpdir)
    print(f"完成：{len(sets)} 个规则集 -> {args.out}/")


if __name__ == "__main__":
    main()
