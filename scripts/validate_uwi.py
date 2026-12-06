#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
WORLDS = ROOT / "worlds"
errors = []


def report(path, line, message):
    errors.append(f"{path.relative_to(ROOT)}:{line}: {message}")


def without_qualifiers(text):
    return re.sub(r"\[[^\]]*\]", "", text)


def root_contour(path, text):
    matches = re.findall(r"\*\*Контур UWI\.\*\*\s*```\n(.*?)\n```", text, re.S)
    if len(matches) != 1:
        report(path, 1, f"ожидается один корневой контур UWI, найдено: {len(matches)}")
        return ""
    return matches[0]


def interworld_kinds(contour):
    """Виды доказательства взаимодействия миров, присутствующие в корневом контуре."""
    kinds = set()
    if re.search(
        r"W/Uni|M/Uni|M\[[^\]]+\]\s*<>|W\[[^\]]+\]\s*<>|<>\s*W\[[^\]]+\]",
        contour,
    ):
        kinds.add("realm")
    for line in contour.splitlines():
        if re.search(r"@M\[[^\]]+\][^\n]*->[^\n]*@M\[", line):
            kinds.add("realm")
        if "<>" in line and re.search(r"->\s*\+?M\[[^\]]+\]", line):
            kinds.add("realm")
        if re.search(r"<>\s*M\[[^\]]+\]", line) and not re.match(
            r"\s*E(?:\[[^\]]*\])?\s*<>\s*M\[", line
        ):
            kinds.add("realm")
    plain = without_qualifiers(contour)
    if (
        re.search(r"\bA(?![A-Za-z?])", plain)
        and re.search(r"\b[HE](?![A-Za-z?])", plain)
        and re.search(r"<>|->", contour)
    ):
        kinds.add("digital")
    if re.search(r"\bS\(", contour) and re.search(r"<>|->", contour):
        kinds.add("nested")
    for line in contour.splitlines():
        plain_line = without_qualifiers(line)
        if not re.search(r"\bD(?![A-Za-z?])", plain_line):
            continue
        if re.search(r"D[^\n]*<>|<>[^\n]*D", line):
            kinds.add("digital")
        elif (
            re.search(r"\bD/", line)
            and re.search(r"->|<>", line)
            and re.search(r"\b[WHE](?![A-Za-z?])", plain_line)
        ):
            kinds.add("digital")
    return kinds


def check_axiom_four(path, text, contour):
    matches = list(re.finditer(r"- \*\*Аксиома 4\*\* — ([^:]+):", text))
    if len(matches) != 1:
        report(path, 1, f"ожидается один пункт Аксиомы 4, найдено: {len(matches)}")
        return
    match = matches[0]
    claimed = match.group(1) == "выполняется"
    kinds = interworld_kinds(contour)
    line = text.count("\n", 0, match.start()) + 1
    if claimed != bool(kinds):
        status = "выполняется" if kinds else "отдельный случай не показан"
        report(path, line, f"пункт Аксиомы 4 противоречит контуру; ожидается статус «{status}»")
    elif claimed:
        bullet = text[text.rfind("\n", 0, match.start()) + 1 : text.find("\n", match.end())]
        if "цифров" in bullet and "digital" not in kinds:
            report(path, line, "пункт Аксиомы 4 называет цифровые контуры, а в корневом контуре их нет")
        if re.search(r"космологическ|вложенн|симуляц|параллельн", bullet) and not kinds & {"nested", "realm"}:
            report(path, line, "пункт Аксиомы 4 называет вложенные или космологические контуры, а в корневом контуре их нет")


def check_basis(path, text, contour):
    if "**Термины онтологии.**" not in text:
        return
    terms = text.split("**Термины онтологии.**", 1)[1].split("## Ответы на ключевые вопросы", 1)[0]
    natural = text.split("## Основания развития (`Basis`)", 1)[1].split("**Термины онтологии.**", 1)[0]
    for formula in re.findall(r"`([^`]+)`", terms):
        formula_position = text.find(f"`{formula}`", text.find("**Термины онтологии.**"))
        line_number = text.count("\n", 0, formula_position) + 1
        if formula not in contour:
            report(path, line_number, f"формула Basis отсутствует в корневом контуре: {formula}")
        if "/Basis[" not in formula:
            continue
        subject, basis = formula.split("/Basis[", 1)
        items = basis.split("]", 1)[0].split(",")
        if len(items) != len(set(items)):
            report(path, line_number, f"повтор основы в формуле: {formula}")
        if (subject == "H" or subject.startswith("H[")) and "biological" not in items:
            report(path, line_number, f"у H отсутствует обязательная biological: {formula}")
        if (subject == "H" or subject.startswith("H[")) and "planet_earth" not in items:
            report(path, line_number, f"у H отсутствует обязательная planet_earth: {formula}")
        if (subject == "A" or subject.startswith("A[")) and not any(
            item == "technological" or item.startswith("technological_") for item in items
        ):
            report(path, line_number, f"у A отсутствует технологическая основа: {formula}")
        if not subject.startswith("Civ[") or "biological" in items:
            continue
        explanations = [
            line
            for line in natural.splitlines()
            if line.startswith("- ") and f"`{subject}`" in line
        ]
        if not explanations or "`biological`" not in explanations[0]:
            continue
        negative = re.search(r"не (?:добавляет|переносит|создаёт|создают|переносится)[^.]*`biological`", explanations[0])
        if not negative:
            report(path, line_number, f"в пояснении названа biological, но её нет в формуле: {formula}")


def check_world(path):
    text = path.read_text()
    contour = root_contour(path, text)
    for number in range(1, 8):
        marker = f"**→ Ключевой вопрос {number}:**"
        if text.count(marker) != 1:
            report(path, 1, f"ожидается один ответ на ключевой вопрос {number}")
    check_axiom_four(path, text, contour)
    check_basis(path, text, contour)


def check_syntax(path):
    text = path.read_text()
    forbidden = [
        "!<>",
        "N → N",
        "1 → 4",
        "biological_galactic",
        "technological_galactic",
        "technological_hegemony",
        "technological_technocore",
        "technological_ouster",
        "technological_amoiete",
        "technological_aenean",
        "technological_federation",
        "technological_vulcan",
        "technological_covenant",
        "biological_federation",
        "ARC@DIA <> W/P",
        "!0.5 V",
        "Alyx.U",
        ".U/G[",
        "REVERSIBLE?(~",
        "aiua -> X",
        "H/E <> Outside",
        "V[1..n] -> E[tines].U",
        "MISMATCH?(H[seldon]",
        "зафиксировано раздела",
    ]
    for line_number, line in enumerate(text.splitlines(), 1):
        for token in forbidden:
            if token in line:
                report(path, line_number, f"устаревшая или неопределённая форма: {token}")
        if re.search(r"<>[;`]?\s*$", line):
            report(path, line_number, "незавершённый оператор <>")
        if re.search(r"!\d+\.\d+", line):
            report(path, line_number, "десятичная дробь в операции разрушения")
        if "[ " in line or " ]" in line:
            report(path, line_number, "пробел на границе уточнения []")
        for match in re.finditer(r"MISMATCH\?\(\s*([^,]+),\s*([^)]*)\)", line):
            carrier = match.group(1).strip()
            if carrier.endswith(".U"):
                carrier = carrier[:-2]
            interaction = match.group(2).strip()
            if not re.match(re.escape(carrier) + r"\s*<>", interaction):
                report(path, line_number, f"носитель MISMATCH? не совпадает с левой стороной взаимодействия: {match.group(0)}")
        for match in re.finditer(r"\[[^\]]*[Вв]опрос[^\]]*\]\([^)]*ontology/questions\.md[^)]*\)", line):
            if not line[match.end():].startswith(" раздела «Открытые вопросы»"):
                report(path, line_number, "после ссылки на вопрос нет названия раздела «Открытые вопросы»")


_anchors = {}


def without_code(text):
    """Текст с удалёнными fenced-блоками и inline-кодом; число строк сохраняется."""
    lines, in_fence = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            lines.append("")
        else:
            lines.append("" if in_fence else re.sub(r"`[^`]*`", "", line))
    return "\n".join(lines)


def file_anchors(path):
    """Якоря заголовков Markdown в стиле GitHub вне fenced-блоков."""
    if path not in _anchors:
        anchors = set()
        in_fence = False
        for line in path.read_text().splitlines():
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            heading = re.match(r"#{1,6} (.+)$", line) if not in_fence else None
            if heading:
                title = re.sub(r"[^\w\- ]", "", heading.group(1).strip().lower())
                anchors.add(title.replace(" ", "-"))
        _anchors[path] = anchors
    return _anchors[path]


def check_links(path):
    for line_number, line in enumerate(without_code(path.read_text()).splitlines(), 1):
        for match in re.finditer(r"\]\(([^)\s]+)\)", line):
            target = match.group(1)
            if re.match(r"[a-z]+:", target):
                continue
            file_part, _, anchor = target.partition("#")
            resolved = (path.parent / file_part).resolve() if file_part else path.resolve()
            if not resolved.is_file():
                report(path, line_number, f"ссылка ведёт на отсутствующий файл: {target}")
            elif anchor and resolved.suffix == ".md" and anchor not in file_anchors(resolved):
                report(path, line_number, f"ссылка ведёт на отсутствующий якорь: {target}")


def check_index(world_paths):
    path = WORLDS / "README.md"
    rows = {}
    for line_number, line in enumerate(path.read_text().splitlines(), 1):
        match = re.match(r"\| .* \| `([^`]+)/` \| UWI v", line)
        if not match:
            continue
        slug = match.group(1)
        rows[slug] = line_number
        cells = line.split("|")
        if len(cells) < 5 or "Аксиом" not in cells[4] or "4" not in cells[4]:
            report(path, line_number, f"в колонке «Что проверяет» нет Аксиомы 4: {slug}")
    for world_path in world_paths:
        slug = world_path.parent.name
        if slug not in rows:
            report(path, 1, f"мир отсутствует в индексе: {slug}")
    for slug in rows:
        if not (WORLDS / slug / "README.md").is_file():
            report(path, rows[slug], f"в индексе указан отсутствующий мир: {slug}")


def main():
    world_paths = sorted(WORLDS.glob("*/README.md"))
    for path in world_paths:
        check_world(path)
    source_paths = world_paths + sorted(WORLDS.glob("*/works/*.md"))
    for path in source_paths:
        check_syntax(path)
        check_links(path)
    check_links(WORLDS / "README.md")
    check_index(world_paths)
    if errors:
        print("\n".join(errors))
        print(f"Проверка UWI: найдено ошибок: {len(errors)}")
        return 1
    print(f"Проверка UWI пройдена: миров: {len(world_paths)}; произведений: {len(source_paths) - len(world_paths)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
