#!/usr/bin/env python3
"""Reads a website's XML sitemap and pages for Editorial. Standard library only.

python3 scan.py https://example.com --out scan [--known old.json] [--max 300]

Writes pages-0.json, pages-1.json ... and scan.json to the out folder, ready for Editorial's database.
--known: a file with pages from the last scan (any JSON or JSON lines holding "items"). Unchanged pages are not read again.
"""
import argparse, gzip, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, urllib.robotparser
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser

AGENT = "Mozilla/5.0 (compatible; EditorialScan/1.0)"
SKIP = re.compile(r"\.(jpe?g|png|gif|webp|svg|pdf|zip|mp4|mp3|css|js|xml|ico|woff2?)$|/(wp-admin|wp-json|cart|checkout|my-account|tag|author|feed)(/|$)", re.I)


def bare(host):
    return re.sub(r"^www\.", "", (host or "").lower())


def key(url):
    p = urllib.parse.urlsplit(url)
    return bare(p.hostname) + p.path.rstrip("/")


def clean(text, most):
    return re.sub(r"\s+", " ", html.unescape(text or "")).strip()[:most]


class Site:
    def __init__(self, start):
        self.start = start
        self.host = bare(urllib.parse.urlsplit(start).hostname)
        self.robots = urllib.robotparser.RobotFileParser()
        self.errors = {}

    def own(self, url):
        p = urllib.parse.urlsplit(url)
        return p.scheme in ("http", "https") and bare(p.hostname) == self.host

    def get(self, url, most=3_000_000):
        req = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "text/html,application/xml,*/*;q=0.5"})
        with urllib.request.urlopen(req, timeout=20) as r:
            if not self.own(r.geturl()):
                raise ValueError("leads to another website")
            data = r.read(most)
            if data[:2] == b"\x1f\x8b":
                data = gzip.GzipFile(fileobj=__import__("io").BytesIO(data)).read(most * 5)
            charset = r.headers.get_content_charset() or "utf-8"
            try:
                return data.decode(charset, "replace"), r.geturl(), r.headers.get_content_type()
            except LookupError:
                return data.decode("utf-8", "replace"), r.geturl(), r.headers.get_content_type()

    def fail(self, e):
        why = f"HTTP {e.code}" if isinstance(e, urllib.error.HTTPError) else type(e).__name__
        self.errors[why] = self.errors.get(why, 0) + 1


def sitemap(site):
    """Returns {url: lastmod} and the sitemap that worked."""
    root = urllib.parse.urljoin(site.start, "/")
    maps = []
    try:
        text, _, _ = site.get(urllib.parse.urljoin(root, "robots.txt"), 500_000)
        site.robots.parse(text.splitlines())
        maps = re.findall(r"^\s*sitemap:\s*(\S+)", text, re.I | re.M)
    except Exception:
        site.robots.parse([])
    queue = [m for m in maps if site.own(m)] + [urllib.parse.urljoin(root, x) for x in ("sitemap.xml", "sitemap_index.xml", "wp-sitemap.xml")]
    seen, pages, first = set(), {}, ""
    listed = len(queue) - 3
    for i, m in enumerate(queue):
        if i >= listed and pages:
            break
        stack = [m]
        while stack and len(seen) < 60 and len(pages) < 20000:
            u = stack.pop()
            if u in seen or not site.own(u):
                continue
            seen.add(u)
            try:
                text, _, _ = site.get(u, 10_000_000)
            except Exception:
                continue
            tag = lambda name, x: next(iter(re.findall(rf"<(?:\w+:)?{name}>\s*(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?\s*</", x, re.S)), "")
            for block in re.findall(r"<(?:\w+:)?sitemap>(.*?)</(?:\w+:)?sitemap>", text, re.S):
                stack.append(html.unescape(tag("loc", block)))
            for block in re.findall(r"<(?:\w+:)?url>(.*?)</(?:\w+:)?url>", text, re.S):
                loc = html.unescape(tag("loc", block))
                if loc and site.own(loc) and not SKIP.search(urllib.parse.urlsplit(loc).path):
                    pages.setdefault(loc, tag("lastmod", block)[:10])
                    first = first or m
    return pages, first


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = self.desc = self.lang = self.date = self.robots = self.canonical = ""
        self.heads, self.links, self.on, self.buf, self.skip = [], [], None, "", 0

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag in ("script", "style", "svg", "noscript"):
            self.skip += 1
        elif tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "meta":
            n = (a.get("name") or a.get("property") or "").lower()
            if n == "description":
                self.desc = a.get("content", "")
            elif n == "robots":
                self.robots = a.get("content", "").lower()
            elif n == "article:modified_time" or (n == "article:published_time" and not self.date):
                self.date = a.get("content", "")[:10]
        elif tag == "link" and "canonical" in a.get("rel", "").lower():
            self.canonical = a.get("href", "")
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag in ("title", "h1", "h2") and not self.skip:
            self.on, self.buf = tag, ""

    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg", "noscript"):
            self.skip = max(0, self.skip - 1)
        elif tag == self.on:
            text = clean(self.buf, 160)
            if tag == "title":
                self.title = self.title or text
            elif text:
                self.heads.append((tag, text))
            self.on = None

    def handle_data(self, data):
        if self.on and not self.skip:
            self.buf += data


def read(site, url, lastmod=""):
    """Returns (item or None, links)."""
    if not site.robots.can_fetch(AGENT, url):
        site.errors["not allowed by robots.txt"] = site.errors.get("not allowed by robots.txt", 0) + 1
        return None, []
    try:
        text, final, kind = site.get(url)
    except Exception as e:
        site.fail(e)
        return None, []
    if "html" not in kind:
        return None, []
    p = Page()
    try:
        p.feed(text)
    except Exception as e:
        site.fail(e)
        return None, []
    links = [urllib.parse.urldefrag(urllib.parse.urljoin(final, h))[0].split("?")[0] for h in p.links]
    links = [u for u in links if site.own(u) and not SKIP.search(urllib.parse.urlsplit(u).path)]
    if "noindex" in p.robots or (p.canonical and site.own(urllib.parse.urljoin(final, p.canonical)) and key(urllib.parse.urljoin(final, p.canonical)) != key(final)):
        return None, links
    h1 = next((t for k, t in p.heads if k == "h1"), "")
    item = {"u": final, "t": h1 or p.title, "h": [t[:120] for k, t in p.heads if k == "h2"][:12], "i": clean(p.desc, 200), "d": lastmod or p.date, "l": p.lang[:10].lower()}
    return item, links


def known(path):
    out = {}

    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get("u"), str) and "t" in x:
                out[key(x["u"])] = x
            else:
                for v in x.values():
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    with open(path, encoding="utf-8") as f:
        text = f.read()
    try:
        walk(json.loads(text))
    except ValueError:
        for line in text.splitlines():
            try:
                walk(json.loads(line))
            except ValueError:
                pass
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--out", required=True)
    ap.add_argument("--known")
    ap.add_argument("--max", type=int, default=300)
    a = ap.parse_args()
    start = a.url if re.match(r"https?://", a.url, re.I) else "https://" + a.url
    site, old = Site(start), known(a.known) if a.known else {}
    urls, where = sitemap(site)
    items, reused, todo = {}, 0, []
    # Newest first, so the pages that matter are read before the limit is reached
    for u, d in sorted(urls.items(), key=lambda x: x[1], reverse=True):
        o = old.get(key(u))
        if o and o.get("h") is not None and d and o.get("d") == d:
            items[key(u)], reused = o, reused + 1
        else:
            todo.append((u, d))
    read_now = 0
    if urls:
        for i in range(0, min(len(todo), a.max), 4):
            batch = todo[i:min(i + 4, a.max)]
            with ThreadPoolExecutor(4) as pool:
                for item, _ in pool.map(lambda x: read(site, *x), batch):
                    if item:
                        items[key(item["u"])] = item
                        read_now += 1
            time.sleep(0.3)
        # Pages past the limit are kept with their address only
        for u, d in todo[a.max:5000]:
            items.setdefault(key(u), old.get(key(u)) or {"u": u, "t": "", "d": d})
    else:
        queue, seen = [start], {key(start)}
        while queue and read_now < a.max:
            u = queue.pop(0)
            item, links = read(site, u)
            if item:
                items[key(item["u"])] = item
                read_now += 1
            for link in links:
                if key(link) not in seen:
                    seen.add(key(link))
                    queue.append(link)
            time.sleep(0.15)
    if not items:
        print("Nothing could be read.", "Problems:", site.errors or "none given")
        sys.exit(1)
    os.makedirs(a.out, exist_ok=True)
    now, rows = int(time.time() * 1000), list(items.values())
    parts = [rows[i:i + 200] for i in range(0, len(rows), 200)]
    for n, part in enumerate(parts):
        with open(os.path.join(a.out, f"pages-{n}.json"), "w", encoding="utf-8") as f:
            json.dump({"at": now, "items": part}, f, ensure_ascii=False)
    with open(os.path.join(a.out, "scan.json"), "w", encoding="utf-8") as f:
        json.dump({"at": now, "from": "sitemap" if urls else "links", "sitemap": where, "count": len(rows), "read": read_now + reused, "parts": len(parts)}, f)
    print(json.dumps({"pages": len(rows), "read": read_now, "unchanged": reused, "files": len(parts), "sitemap": where or "none found, so links were followed", "problems": site.errors}))


if __name__ == "__main__":
    main()
