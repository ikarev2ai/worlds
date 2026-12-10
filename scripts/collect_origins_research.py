from concurrent.futures import ThreadPoolExecutor
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
import json
import re
import time

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "origins-research"
SKIP = {"tolkien-arda", "dan-simmons-hyperion", "marvel-shared-universe"}
TERMS = {
    "development", "production", "writing", "publication", "publication history",
    "background", "conception", "conception and development", "origin", "origins",
    "creation", "history", "production history", "development history", "design",
    "game design", "production design", "pre-production", "filming", "screenplay",
    "source material", "adaptation", "adaptations", "release", "announcement",
    "story", "narrative", "writing and development", "development and release",
    "concept", "influences", "literary influences", "composition", "sequels",
    "legacy", "expanded universe", "other media", "franchise", "создание",
    "создание и релиз", "разработка", "разработка и поддержка игры", "история",
    "публикация", "съёмки", "сценарий", "производство", "премьера", "продолжение",
}


class Extractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.citations = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in {"script", "style", "sup"}:
            self.skip += 1
        if tag == "a" and attrs.get("href", "").startswith("#cite_note"):
            self.citations.append(attrs["href"][1:])
        if tag in {"p", "li", "h2", "h3", "tr"}:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style", "sup"} and self.skip:
            self.skip -= 1
        if tag in {"p", "li", "h2", "h3", "tr"}:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)

    def text(self):
        text = unescape("".join(self.parts))
        return "\n".join(re.sub(r"\s+", " ", line).strip() for line in text.splitlines() if line.strip())


def text(fragment):
    parser = Extractor()
    parser.feed(fragment)
    return parser.text(), parser.citations


def source_url(path):
    for line in path.read_text().splitlines():
        if line.startswith("- [Энциклопедическая"):
            return re.search(r"\]\((https?://.*)\)", line).group(1)
    return ""


def main_source(html):
    match = re.search(r'<div[^>]*class="[^"]*mw-content-(?:ltr|rtl)[^"]*mw-parser-output[^"]*"[^>]*>', html)
    if not match:
        match = re.search(r'<div[^>]*class="[^"]*mw-parser-output[^"]*"[^>]*>', html)
    if not match:
        return html
    start = match.start()
    end = html.find('<div class="printfooter"', start)
    return html[start:end if end > start else len(html)]


def references(html):
    refs = {}
    for match in re.finditer(r'<li[^>]+id="(cite_note[^"]*)"[^>]*>(.*?)</li>', html, re.S):
        urls = re.findall(r'<a[^>]+class="[^"]*external[^"]*"[^>]+href="([^"]+)"', match.group(2))
        if not urls:
            urls = re.findall(r'href="(https?://[^"]+)"', match.group(2))
        refs[match.group(1)] = [unescape(url) for url in urls]
    return refs


def collect(path):
    url = source_url(path)
    if not url or "wikipedia.org" not in url:
        return path.parent.name, url, "", "non-wikipedia"
    req = Request(url, headers={"User-Agent": "UWI-Origins-Research/1.0 (documentation research)"})
    try:
        with urlopen(req, timeout=45) as response:
            html = response.read().decode("utf-8")
        body = main_source(html)
        refs = references(html)
        headings = list(re.finditer(r'<h([23])[^>]*>(.*?)</h\1>', body, re.S))
        first = headings[0].start() if headings else len(body)
        lead, _ = text(body[:first])
        selected = []
        for i, heading in enumerate(headings):
            title, _ = text(heading.group(2))
            title = re.sub(r"\[edit\]|\[править.*\]", "", title).strip()
            normalized = title.lower().strip()
            end = len(body)
            for following in headings[i + 1:]:
                if int(following.group(1)) <= int(heading.group(1)):
                    end = following.start()
                    break
            if normalized not in TERMS:
                continue
            if heading.group(1) == "2" and normalized in {"production", "производство"}:
                has_development = any(
                    int(h.group(1)) == 3 and h.start() > heading.start() and h.start() < end and text(h.group(2))[0].lower() in TERMS
                    for h in headings[i + 1:]
                )
                if has_development:
                    continue
            content, citations = text(body[heading.start():end])
            if len(content) > 35000:
                content = content[:35000] + "\n[...]"
            urls = []
            for citation in citations:
                for ref in refs.get(citation, []):
                    if ref not in urls:
                        urls.append(ref)
            selected.append(f"## {title}\n{content}\n\nCITED SOURCES\n" + "\n".join(urls))
        result = f"SOURCE: {url}\n\n## LEAD\n{lead}\n\n" + "\n\n".join(selected)
        return path.parent.name, url, result, "ok" if selected else "lead-only"
    except Exception as exc:
        return path.parent.name, url, "", f"error: {exc}"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    paths = [p for p in sorted((ROOT / "origins").glob("*/README.md")) if p.parent.name not in SKIP]
    statuses = {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        for slug, url, content, status in pool.map(collect, paths):
            statuses[slug] = {"url": url, "status": status}
            if content:
                (OUT / f"{slug}.txt").write_text(content, encoding="utf-8")
            print(slug, status)
            time.sleep(0.1)
    (OUT / "status.json").write_text(json.dumps(statuses, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
