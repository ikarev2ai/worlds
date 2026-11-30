#!/usr/bin/env python3

import argparse
import hashlib
import json
import os
import posixpath
import re
import shutil
import sys
import tempfile
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
from urllib.parse import quote, unquote, urlsplit

from jinja2 import Environment, FileSystemLoader, select_autoescape
from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin


ROOT = Path(__file__).resolve().parents[1]
WEB_ROOT = Path(__file__).resolve().parent
DEFAULT_REPOSITORY_URL = "https://github.com/ikarev2ai/worlds"
DEFAULT_LANGUAGES = ("ru", "en")


class BuildError(Exception):
    pass


@dataclass
class Document:
    source: Path
    rel_source: str
    source_key: str
    kind: str
    route: str
    logical_route: str
    language: str
    title: str = ""
    text: str = ""
    content: str = ""
    plain_text: str = ""
    anchors: Set[str] = field(default_factory=set)
    parent: Optional["Document"] = None
    children: List["Document"] = field(default_factory=list)


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: List[str] = []

    def handle_data(self, data: str) -> None:
        if data.strip():
            self.parts.append(data.strip())

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag in {"p", "div", "li", "tr", "h1", "h2", "h3", "h4", "pre", "blockquote"}:
            self.parts.append("\n")


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: Set[str] = set()
        self.references: List[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        for name in ("href", "src"):
            if values.get(name):
                self.references.append(values[name])


def load_locale(language: str) -> dict:
    source = WEB_ROOT / "locales" / f"{language}.json"
    if not source.is_file():
        raise BuildError(f"Отсутствует ресурс локализации: {source}")
    return json.loads(source.read_text(encoding="utf-8"))


def language_root(root: Path, language: str) -> Path:
    return root if language == "ru" else root / language


def localized_route(language: str, logical_route: str) -> str:
    if language == "ru":
        return logical_route
    return f"{language}/{logical_route}" if logical_route else language


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Собрать статический HTML-сайт из Markdown-источников UWI."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="Корень репозитория с русскими источниками и переводами.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Каталог результата (по умолчанию: <root>/dist/html).",
    )
    parser.add_argument(
        "--repository-url",
        default=DEFAULT_REPOSITORY_URL,
        help="Базовый URL ссылок на непубликуемые файлы проекта.",
    )
    parser.add_argument(
        "--languages",
        default=",".join(DEFAULT_LANGUAGES),
        help="Языки сборки через запятую: ru,en или только ru для работы с оригиналом.",
    )
    return parser.parse_args()


def discover_documents(root: Path, language: str) -> List[Document]:
    source_root = language_root(root, language)
    required = [
        source_root / "README.md",
        source_root / "ontology" / "manifest.md",
        source_root / "ontology" / "questions.md",
        source_root / "worlds" / "README.md",
        source_root / "prompts" / "README.md",
        source_root / "ontology" / "system-prompt.md",
        source_root / "theories" / "README.md",
    ]
    missing = [str(path.relative_to(root)) for path in required if not path.is_file()]
    if missing:
        raise BuildError("Отсутствуют обязательные источники: " + ", ".join(missing))

    def document(source: Path, kind: str, logical_route: str) -> Document:
        return Document(
            source=source,
            rel_source=source.relative_to(root).as_posix(),
            source_key=source.relative_to(source_root).as_posix(),
            kind=kind,
            route=localized_route(language, logical_route),
            logical_route=logical_route,
            language=language,
        )

    documents = [
        document(required[0], "home", ""),
        document(required[1], "ontology", "ontology"),
        document(required[2], "questions", "ontology/questions"),
        document(required[3], "worlds_index", "worlds"),
        document(required[4], "prompts_index", "prompts"),
        document(required[6], "theories_index", "theories"),
    ]
    for prompt_source in sorted((source_root / "prompts").glob("v*.md"), key=lambda path: path.name):
        documents.append(
            document(prompt_source, "prompt", f"prompts/{prompt_source.stem}")
        )
    worlds_root = source_root / "worlds"
    for world_dir in sorted(worlds_root.iterdir(), key=lambda path: path.name):
        if not world_dir.is_dir():
            continue
        source = world_dir / "README.md"
        if not source.is_file():
            continue
        world = document(source, "world", f"worlds/{world_dir.name}")
        documents.append(world)
        works_dir = world_dir / "works"
        if not works_dir.is_dir():
            continue
        for work_source in sorted(works_dir.glob("*.md"), key=lambda path: path.name):
            work = document(
                work_source,
                "work",
                f"{world.logical_route}/works/{work_source.stem}",
            )
            work.parent = world
            world.children.append(work)
            documents.append(work)

    theories_root = source_root / "theories"
    for theory_dir in sorted(theories_root.iterdir(), key=lambda path: path.name):
        if not theory_dir.is_dir():
            continue
        source = theory_dir / "README.md"
        if source.is_file():
            documents.append(document(source, "theory", f"theories/{theory_dir.name}"))

    routes: Dict[str, Document] = {}
    sources: Dict[Path, Document] = {}
    for item in documents:
        if item.route in routes:
            raise BuildError(f"Дублируется маршрут: {item.route}")
        resolved_source = item.source.resolve()
        if resolved_source in sources:
            raise BuildError(f"Источник опубликован дважды: {item.rel_source}")
        routes[item.route] = item
        sources[resolved_source] = item
    return documents


def inline_text(token) -> str:
    parts: List[str] = []
    for child in token.children or []:
        if child.type in {"text", "code_inline"}:
            parts.append(child.content)
        elif child.type == "image":
            parts.append(child.content)
    return "".join(parts).strip()


def route_url(current_route: str, target_route: str) -> str:
    relative = posixpath.relpath(target_route or ".", start=current_route or ".")
    return "./" if relative == "." else relative + "/"


def asset_url(current_route: str, asset: str) -> str:
    return posixpath.relpath(asset, start=current_route or ".")


def repository_file_url(repository_url: str, root: Path, target: Path) -> str:
    relative = target.relative_to(root).as_posix()
    return f"{repository_url.rstrip('/')}/blob/main/{quote(relative)}"


def rewrite_link(
    document: Document,
    href: str,
    root: Path,
    documents_by_source: Dict[Path, Document],
    repository_url: str,
) -> str:
    parsed = urlsplit(href)
    if parsed.scheme or parsed.netloc:
        return href
    fragment = unquote(parsed.fragment)
    if not parsed.path:
        if fragment and fragment not in document.anchors:
            raise BuildError(f"{document.rel_source}: не найден якорь #{fragment}")
        return href
    if parsed.path.startswith("/"):
        raise BuildError(f"{document.rel_source}: абсолютный путь не поддерживается: {href}")

    target = (document.source.parent / unquote(parsed.path)).resolve()
    try:
        target.relative_to(root)
    except ValueError as error:
        raise BuildError(f"{document.rel_source}: ссылка выходит за корень проекта: {href}") from error
    if not target.exists():
        raise BuildError(f"{document.rel_source}: не найдена цель ссылки: {href}")

    target_document = documents_by_source.get(target)
    suffix = f"#{fragment}" if fragment else ""
    if target_document is None:
        return repository_file_url(repository_url, root, target) + suffix
    if target_document.language != document.language:
        raise BuildError(f"{document.rel_source}: ссылка пересекает языковые деревья: {href}")
    if fragment and fragment not in target_document.anchors:
        raise BuildError(f"{document.rel_source}: не найден якорь {target_document.rel_source}#{fragment}")
    if target_document is document and fragment:
        return suffix
    return route_url(document.route, target_document.route) + suffix


def walk_tokens(tokens) -> None:
    for token in tokens:
        yield token
        if token.children:
            yield from walk_tokens(token.children)


def presentation_markdown(document: Document, ui: dict) -> str:
    if document.kind != "world" or not document.children:
        return document.text
    lines = document.text.splitlines()
    header = ui["works_source_header"]
    try:
        start = next(index for index, line in enumerate(lines) if line.strip() == header)
    except StopIteration as error:
        raise BuildError(f"{document.rel_source}: не найдена таблица произведений") from error
    end = start + 2
    while end < len(lines) and lines[end].strip().startswith("|"):
        end += 1
    rows = lines[start + 2:end]
    children_by_source = {child.source.resolve(): child for child in document.children}
    simplified = [
        f"| {ui['works_name_column']} | {ui['works_contribution_column']} |",
        "|--------------|---------------------|",
    ]
    used_sources = set()
    for row in rows:
        cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
        if len(cells) != 5:
            raise BuildError(f"{document.rel_source}: неожиданная строка таблицы: {row}")
        link_match = re.search(r"\]\(([^)]+\.md)\)", cells[2])
        if not link_match:
            raise BuildError(f"{document.rel_source}: не найдена ссылка произведения: {row}")
        work_source = (document.source.parent / link_match.group(1)).resolve()
        child = children_by_source.get(work_source)
        if child is None:
            raise BuildError(f"{document.rel_source}: произведение не найдено: {link_match.group(1)}")
        relative_source = child.source.relative_to(document.source.parent).as_posix()
        simplified.append(f"| [{cells[0]}]({relative_source}) | {cells[4]} |")
        used_sources.add(work_source)
    if used_sources != set(children_by_source):
        raise BuildError(f"{document.rel_source}: таблица не совпадает с файлами произведений")
    return "\n".join(lines[:start] + simplified + lines[end:]) + "\n"


def question_patterns(ui: dict) -> Tuple[re.Pattern, re.Pattern, re.Pattern]:
    word = re.escape(ui["question_word"])
    lead = re.compile(word + r"\s+\d+[.:]")
    start = re.compile(r"^(?:#{1,6}\s+|\*\*)?" + lead.pattern, re.MULTILINE)
    rendered = re.compile(r"<h[1-6][^>]*>" + lead.pattern + r"|<p><strong>" + lead.pattern)
    return lead, start, rendered


def is_question_start(inline, question_lead: re.Pattern) -> bool:
    return bool(question_lead.match(inline.content.lstrip().lstrip("*")))


def question_list_tokens(tokens, question_lead: re.Pattern) -> List:
    kept: List = []
    in_heading = False
    in_question = False
    for index, token in enumerate(tokens):
        if token.type == "heading_close":
            kept.append(token)
            in_heading = False
            continue
        if token.type == "heading_open":
            in_heading = True
            in_question = int(token.tag[1]) > 2 or is_question_start(tokens[index + 1], question_lead)
        elif token.type == "paragraph_open" and not in_question:
            in_question = is_question_start(tokens[index + 1], question_lead)
        if in_heading or in_question:
            kept.append(token)
    return kept


def home_tokens(tokens: List, ui: dict) -> List:
    start = next(index for index, token in enumerate(tokens) if token.type == "paragraph_open")
    end = next(index for index in range(start, len(tokens)) if tokens[index].type == "paragraph_close")
    lead = ui["home_title"] + ":"
    for child in tokens[start + 1].children:
        if child.type == "text" and child.content.startswith(lead):
            child.content = child.content[len(lead):].lstrip()
            child.content = child.content[0].upper() + child.content[1:]
    example_start = next(
        (
            index
            for index, token in enumerate(tokens)
            if token.type == "heading_open"
            and token.tag == "h2"
            and inline_text(tokens[index + 1]) == ui["examples_heading"]
        ),
        None,
    )
    if example_start is None:
        raise BuildError("README.md: не найден раздел вводных примеров")
    example_end = next(
        (
            index
            for index in range(example_start + 1, len(tokens))
            if tokens[index].type == "heading_open" and tokens[index].tag == "h2"
        ),
        len(tokens),
    )
    return tokens[start:end + 1] + tokens[example_start:example_end]


def current_prompt(root: Path, language: str) -> Tuple[str, str]:
    source_root = language_root(root, language)
    source = source_root / "ontology" / "system-prompt.md"
    text = source.read_text(encoding="utf-8")
    block = re.search(r"^```\n(.*?)^```", text, re.MULTILINE | re.DOTALL)
    if block is None:
        raise BuildError(f"{source.relative_to(root)}: не найден блок промпта")
    prompt_text = block.group(1).rstrip("\n")
    version = re.search(r"^SYSTEM_PROTOCOL: UWI (v\d+\.\d+)\b", prompt_text, re.MULTILINE)
    if version is None:
        raise BuildError(f"{source.relative_to(root)}: не найдена версия SYSTEM_PROTOCOL")
    prompt_version = version.group(1)
    snapshot = source_root / "prompts" / f"{prompt_version}.md"
    if not snapshot.is_file():
        raise BuildError(f"Отсутствует текущий снимок промпта: {snapshot.relative_to(root)}")
    if snapshot.read_text(encoding="utf-8") != text:
        raise BuildError(f"Текущий снимок {snapshot.relative_to(root)} не совпадает с системным промптом")
    return prompt_version, prompt_text


def fenced_blocks(text: str) -> List[str]:
    return re.findall(r"^```[^\n]*\n(.*?)^```", text, re.MULTILINE | re.DOTALL)


def inline_code_spans(text: str) -> List[str]:
    return re.findall(r"`([^`\n]+)`", text)


def check_translation_sync(documents: List[Document], root: Path, languages: List[str]) -> None:
    if "ru" not in languages:
        return
    russian = {item.source_key: item for item in documents if item.language == "ru"}
    for language in languages:
        if language == "ru":
            continue
        translated = {item.source_key: item for item in documents if item.language == language}
        missing = sorted(set(russian) - set(translated))
        extra = sorted(set(translated) - set(russian))
        if missing or extra:
            details = []
            if missing:
                details.append("отсутствуют: " + ", ".join(missing))
            if extra:
                details.append("лишние: " + ", ".join(extra))
            raise BuildError(f"Дерево перевода {language} не совпадает: " + "; ".join(details))

        hash_source = language_root(root, language) / "source-hashes.json"
        if not hash_source.is_file():
            raise BuildError(f"Отсутствует реестр синхронизации: {hash_source.relative_to(root)}")
        recorded = json.loads(hash_source.read_text(encoding="utf-8"))
        if set(recorded) != set(translated):
            raise BuildError(f"Реестр {hash_source.relative_to(root)} не совпадает с деревом переводов")
        stale = sorted(
            key
            for key, item in russian.items()
            if recorded.get(key) != hashlib.sha256(item.text.encode("utf-8")).hexdigest()
        )
        if stale:
            raise BuildError(f"Устаревшие переводы {language}: " + ", ".join(stale))

        for key, item in translated.items():
            if item.kind == "prompt":
                continue
            original_blocks = fenced_blocks(russian[key].text)
            translated_blocks = fenced_blocks(item.text)
            if original_blocks != translated_blocks:
                raise BuildError(f"{item.rel_source}: контуры UWI не совпадают с русским источником")
            original_inline = inline_code_spans(russian[key].text)
            translated_inline = inline_code_spans(item.text)
            if len(original_inline) != len(translated_inline):
                raise BuildError(f"{item.rel_source}: число inline-блоков не совпадает с русским источником")
            for original_code, translated_code in zip(original_inline, translated_inline):
                if not re.search(r"[А-Яа-яЁё]", original_code) and original_code != translated_code:
                    raise BuildError(f"{item.rel_source}: inline-термин не совпадает с русским источником: {original_code}")


def render_documents(
    documents: List[Document], root: Path, repository_url: str, locales: Dict[str, dict], languages: List[str]
) -> None:
    for document in documents:
        document.text = document.source.read_text(encoding="utf-8")
    check_translation_sync(documents, root, languages)

    documents_by_source = {document.source.resolve(): document for document in documents}
    tokens_by_source = {}
    for document in documents:
        ui = locales[document.language]
        markdown = MarkdownIt("commonmark", {"html": False, "linkify": False}).enable("table")
        anchors_plugin(markdown, min_level=1, max_level=6)
        tokens = markdown.parse(presentation_markdown(document, ui))
        tokens_by_source[document.source.resolve()] = tokens

        for index, token in enumerate(tokens):
            if token.type == "heading_open":
                anchor = token.attrs.get("id")
                if anchor:
                    document.anchors.add(anchor)
                if not document.title and index + 1 < len(tokens):
                    document.title = inline_text(tokens[index + 1])
        if not document.title:
            raise BuildError(f"{document.rel_source}: отсутствует заголовок первого уровня")
        if document.kind == "home":
            document.title = ui["home_title"]

    for document in documents:
        ui = locales[document.language]
        question_lead, question_start, rendered_question = question_patterns(ui)
        markdown = MarkdownIt("commonmark", {"html": False, "linkify": False}).enable("table")
        tokens = tokens_by_source[document.source.resolve()]
        if document.kind == "theories_index":
            tokens = []
        elif document.kind == "questions":
            tokens = question_list_tokens(tokens, question_lead)
        elif document.kind == "home":
            tokens = home_tokens(tokens, ui)
        for token in walk_tokens(tokens):
            if token.type == "link_open" and token.attrs.get("href"):
                token.attrs["href"] = rewrite_link(
                    document,
                    token.attrs["href"],
                    root,
                    documents_by_source,
                    repository_url,
                )
        document.content = markdown.renderer.render(tokens, markdown.options, {})
        document.content = document.content.replace(
            "<table>",
            f'<div class="table-scroll" tabindex="0" role="region" aria-label="{ui["table_aria"]}"><table>',
        ).replace("</table>", "</table></div>")
        document.content = document.content.replace("<pre>", '<pre tabindex="0">')
        if document.kind == "ontology":
            key_question_heading = re.compile(
                r"<p><strong>(" + re.escape(ui["key_question_word"]) + r" \d+\..*?)</strong></p>"
            )
            document.content, key_questions = key_question_heading.subn(
                r'<p class="key-question"><strong>\1</strong></p>',
                document.content,
            )
            if key_questions != 7:
                raise BuildError(f"{document.rel_source}: ожидалось 7 ключевых вопросов, найдено {key_questions}")

        extractor = TextExtractor()
        extractor.feed(document.content)
        document.plain_text = re.sub(r"\s+", " ", " ".join(extractor.parts)).strip()
        if document.kind == "questions" and len(question_start.findall(document.text)) != len(
            rendered_question.findall(document.content)
        ):
            raise BuildError(f"{document.rel_source}: вопрос потерян при сокращении страницы")


def navigation(
    document: Document,
    documents_by_route: Dict[str, Document],
    documents_by_language_route: Dict[Tuple[str, str], Document],
    locales: Dict[str, dict],
) -> dict:
    parent = document.parent
    siblings = parent.children if parent else []

    def target(logical_route: str) -> Document:
        return documents_by_language_route[(document.language, logical_route)]

    return {
        "home": route_url(document.route, target("").route),
        "default_home": route_url(document.route, documents_by_language_route[("ru", "")].route),
        "ontology": route_url(document.route, target("ontology").route),
        "questions": route_url(document.route, target("ontology/questions").route),
        "worlds": route_url(document.route, target("worlds").route),
        "theories": route_url(document.route, target("theories").route),
        "prompts": route_url(document.route, target("prompts").route),
        "parent": route_url(document.route, parent.route) if parent else None,
        "siblings": [
            {"title": sibling.title, "url": route_url(document.route, sibling.route), "current": sibling is document}
            for sibling in siblings
        ],
        "children": [
            {"title": child.title, "url": route_url(document.route, child.route)}
            for child in document.children
        ],
        "world_list": [
            {"title": world.title, "url": route_url(document.route, world.route)}
            for world in documents_by_route.values()
            if world.kind == "world" and world.language == document.language
        ],
        "theory_list": [
            {"title": theory.title, "url": route_url(document.route, theory.route)}
            for theory in documents_by_route.values()
            if theory.kind == "theory" and theory.language == document.language
        ],
        "languages": [
            {
                "code": language,
                "label": locales[language]["label"],
                "url": route_url(
                    document.route,
                    documents_by_language_route[(language, document.logical_route)].route,
                ),
                "current": language == document.language,
            }
            for language in locales
        ],
    }


def render_site(
    staging: Path,
    documents: List[Document],
    prompts: Dict[str, Tuple[str, str]],
    locales: Dict[str, dict],
) -> None:
    environment = Environment(
        loader=FileSystemLoader(str(WEB_ROOT / "templates")),
        autoescape=select_autoescape(["html"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = environment.get_template("base.html")
    documents_by_route = {document.route: document for document in documents}
    documents_by_language_route = {
        (document.language, document.logical_route): document for document in documents
    }

    for document in sorted(documents, key=lambda item: item.route):
        ui = locales[document.language]
        nav = navigation(document, documents_by_route, documents_by_language_route, locales)
        world_list = sorted(
            [item for item in documents if item.kind == "world" and item.language == document.language],
            key=lambda item: item.title.casefold(),
        )
        nav["world_list"] = [
            {"title": world.title.split(" — ", 1)[0], "url": route_url(document.route, world.route)}
            for world in world_list
        ]
        prompt_version, prompt_text = prompts[document.language]
        prompt_prefix = localized_route(document.language, "prompts")
        language_home = documents_by_language_route[(document.language, "")]
        html = template.render(
            document=document,
            ui=ui,
            content=document.content,
            nav=nav,
            prompt_version=prompt_version,
            prompt_text=prompt_text,
            prompt_raw=asset_url(document.route, f"{prompt_prefix}/{prompt_version}.md"),
            raw_source=(
                asset_url(document.route, f"{prompt_prefix}/{document.source.name}")
                if document.kind == "prompt"
                else None
            ),
            root_prefix=route_url(document.route, language_home.route),
            stylesheet=asset_url(document.route, "assets/site.css"),
            favicon=asset_url(document.route, "assets/favicon.svg"),
            script=asset_url(document.route, "assets/search.js"),
            prompt_script=asset_url(document.route, "assets/prompt.js"),
        )
        destination = staging / document.route / "index.html"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(html, encoding="utf-8")

    for language in locales:
        language_documents = [document for document in documents if document.language == language]
        search_index = [
            {
                "kind": document.kind,
                "title": document.title,
                "url": f"{document.logical_route}/" if document.logical_route else "",
                "parent": document.parent.title if document.parent else "",
                "text": document.plain_text,
            }
            for document in sorted(language_documents, key=lambda item: item.route)
        ]
        destination = staging / localized_route(language, "search-index.json")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(
            json.dumps(search_index, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    (staging / ".nojekyll").write_text("", encoding="utf-8")


def check_generated_site(staging: Path) -> None:
    pages: Dict[Path, PageParser] = {}
    for html_path in sorted(staging.rglob("*.html")):
        parser = PageParser()
        parser.feed(html_path.read_text(encoding="utf-8"))
        pages[html_path.resolve()] = parser

    for html_path, parser in pages.items():
        for reference in parser.references:
            parsed = urlsplit(reference)
            if parsed.scheme or parsed.netloc or reference.startswith("data:"):
                continue
            fragment = unquote(parsed.fragment)
            if not parsed.path:
                target = html_path
            else:
                target = (html_path.parent / unquote(parsed.path)).resolve()
                if target.is_dir():
                    target = target / "index.html"
            if not target.is_file():
                relative_source = html_path.relative_to(staging)
                raise BuildError(f"{relative_source}: не найдена сгенерированная цель: {reference}")
            if fragment and target.suffix == ".html":
                target_parser = pages.get(target.resolve())
                if target_parser is None or fragment not in target_parser.ids:
                    relative_source = html_path.relative_to(staging)
                    raise BuildError(f"{relative_source}: не найден сгенерированный якорь: {reference}")


def write_manifest(staging: Path, documents: List[Document]) -> None:
    russian = {item.source_key: item for item in documents if item.language == "ru"}
    manifest = {
        "documents": [
            {
                "route": document.route,
                "logical_route": document.logical_route,
                "language": document.language,
                "source": document.rel_source,
                "source_sha256": hashlib.sha256(document.text.encode("utf-8")).hexdigest(),
                "translation_source": (
                    russian[document.source_key].rel_source if document.language != "ru" else None
                ),
                "translation_source_sha256": (
                    hashlib.sha256(russian[document.source_key].text.encode("utf-8")).hexdigest()
                    if document.language != "ru"
                    else None
                ),
                "type": document.kind,
            }
            for document in sorted(documents, key=lambda item: item.route)
        ]
    }
    (staging / "build-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def publish(staging: Path, output: Path) -> None:
    backup = output.parent / f".{output.name}-backup-{os.getpid()}"
    try:
        if output.exists():
            if not output.is_dir():
                raise BuildError(f"Результат не является каталогом: {output}")
            output.rename(backup)
        staging.rename(output)
    except Exception:
        if backup.exists() and not output.exists():
            backup.rename(output)
        raise
    finally:
        if staging.exists():
            shutil.rmtree(staging)
        if backup.exists():
            shutil.rmtree(backup)


def build(root: Path, output: Path, repository_url: str, languages: List[str]) -> List[Document]:
    root = root.resolve()
    output = output.resolve()
    if not root.is_dir():
        raise BuildError(f"Корень исходников не найден: {root}")
    if "en" in languages and "ru" not in languages:
        raise BuildError("Английская сборка требует одновременного указания русского источника: --languages ru,en")
    locales = {language: load_locale(language) for language in languages}
    documents = []
    for language in languages:
        documents.extend(discover_documents(root, language))
    prompts = {}
    for language in languages:
        prompts[language] = current_prompt(root, language)
    versions = {version for version, text in prompts.values()}
    if len(versions) != 1:
        raise BuildError("Версии системных промптов различаются между языками")
    render_documents(documents, root, repository_url, locales, languages)

    output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=f".{output.name}-", dir=output.parent))
    try:
        shutil.copytree(WEB_ROOT / "assets", staging / "assets")
        for language in languages:
            source_root = language_root(root, language)
            for source in sorted((source_root / "prompts").glob("*.md"), key=lambda path: path.name):
                destination = staging / localized_route(language, "prompts") / source.name
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, destination)
        render_site(staging, documents, prompts, locales)
        write_manifest(staging, documents)
        check_generated_site(staging)
        publish(staging, output)
    except Exception:
        if staging.exists():
            shutil.rmtree(staging)
        raise
    return documents


def selected_languages(value: str) -> List[str]:
    languages = value.split(",")
    if any(language not in DEFAULT_LANGUAGES for language in languages) or len(set(languages)) != len(languages):
        raise BuildError("Некорректный список языков; доступны: ru,en или ru")
    return languages


def main() -> int:
    args = parse_args()
    output = args.output or args.root / "dist" / "html"
    try:
        languages = selected_languages(args.languages)
        documents = build(args.root, output, args.repository_url, languages)
    except (BuildError, OSError, ValueError) as error:
        print(f"Ошибка сборки: {error}", file=sys.stderr)
        return 1
    worlds = sum(document.kind == "world" for document in documents)
    works = sum(document.kind == "work" for document in documents)
    theories = sum(document.kind == "theory" for document in documents)
    print(f"Готово: {output.resolve()}")
    print(f"Документы: {len(documents)}; миры: {worlds}; произведения: {works}; теории: {theories}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
