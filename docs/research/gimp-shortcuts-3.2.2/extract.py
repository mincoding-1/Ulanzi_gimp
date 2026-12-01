import ast
import csv
from pathlib import Path
import re
import sys

root, product, output = map(Path, sys.argv[1:])
lex = re.compile(r'"(?:\\.|[^"\\])*"|/\*[\s\S]*?\*/|//[^\n]*|[A-Za-z_]\w*|[^\s]')
types = re.compile(r'Gimp(?:Toggle|Enum|Radio|String|Double)?ActionEntry')


def tokens(path):
    text = path.read_text()
    # Linux release, not Windows, development, or disabled conditional blocks.
    conditions = []
    lines = []
    for line in text.splitlines(keepends=True):
        if re.match(r'^\s*#\s*if', line):
            condition = line.strip()
            supported = {"#if 0", "#if defined(G_OS_WIN32)", "#ifndef GIMP_RELEASE",
                         "#ifdef GIMP_UNSTABLE"}
            if condition not in supported:
                # Non-action files can use unrelated conditions. Reject these only
                # for the tables, where a wrong branch could change the totals.
                if path.name.endswith("-actions.c"):
                    raise ValueError((path.name, condition))
            conditions.append(False)
        elif re.match(r'^\s*#\s*else\b', line):
            conditions[-1] = not conditions[-1]
        elif re.match(r'^\s*#\s*elif\b', line):
            raise ValueError((path.name, line))
        elif re.match(r'^\s*#\s*endif\b', line):
            conditions.pop()
        elif not line.lstrip().startswith("#") and all(conditions):
            lines.append(line)
    return [s for s in lex.findall("".join(lines))
            if not s.startswith(("/*", "//"))]


def items(t, pos):
    end = {"(": ")", "{": "}", "[": "]"}[t[pos]]
    groups, group = [], []
    i = pos + 1
    while t[i] != end:
        token = t[i]
        if token in {"(", "{", "["}:
            _, j = items(t, i)
            group += t[i:j]
            i = j
            continue
        if token == ",":
            if group:
                groups.append(group)
            group = []
        else:
            group.append(token)
        i += 1
    if group:
        groups.append(group)
    return groups, i+1


def strings(t):
    return [ast.literal_eval(s) for s in t if s.startswith('"')]


rows = {}
for file in sorted((root / "app/actions").glob("*-actions.c")):
    t = tokens(file)
    for i, token in enumerate(t):
        if not types.fullmatch(token) or t[i+2:i+6] != ["[", "]", "=", "{"]:
            continue
        for row in items(t, i+5)[0]:
            if row[0] != "{":
                print(f"Not expanded: {file.name}: {t[i+1]} ({row[0]})", file=sys.stderr)
                continue
            fields = items(row, 0)[0]
            name, = strings(fields[0])
            if len(fields) >= 5 and fields[4][0] != "{":
                raise ValueError((name, fields))
            labels = strings(fields[2])
            rows[name] = (labels[-1] if labels else "", strings(fields[4]) if len(fields) >= 5 else [], file.name)

tools_dir = root / "app/tools"
registered_tools = set(re.findall(r"\bgimp_\w+_tool_register\b",
                                  (tools_dir / "gimp-tools.c").read_text()))
for file in sorted(tools_dir.glob("*tool.c")):
    text = file.read_text()
    if not registered_tools.intersection(re.findall(r"\bgimp_\w+_tool_register\b", text)):
        continue
    t = tokens(file)
    for i in range(len(t)-4):
        if t[i:i+5] != ["(", "*", "callback", ")", "("]:
            continue
        args = items(t, i+4)[0]
        tool_id, = strings(args[4])
        assert tool_id.startswith("gimp-") and tool_id.endswith("-tool"), tool_id
        if strings(args[7]):
            slug = f"tools-{tool_id[5:-5]}"
            rows[slug] = (strings(args[7])[-1], strings(args[8]), file.name)

plugin_ids = {
    "rectangle-select": "tools-rect-select", "ellipse-select": "tools-ellipse-select",
    "free-select": "tools-free-select", "fuzzy-select": "tools-fuzzy-select",
    "zoom-in": "view-zoom-in", "zoom-out": "view-zoom-out", "zoom-100": "view-zoom-1-1",
    "zoom-fit": "view-zoom-fit-in", "new-image": "image-new", "new-layer": "layers-new",
    "duplicate-layer": "layers-duplicate", "swap-colors": "context-colors-swap",
    "default-colors": "context-colors-default", "quick-mask": "quick-mask-toggle",
    "brush-size-decrease": "tools-size-decrease", "brush-size-increase": "tools-size-increase",
    "brush-opacity-decrease": "tools-opacity-decrease", "brush-opacity-increase": "tools-opacity-increase",
    "layer-select-above": "layers-select-previous", "layer-select-below": "layers-select-next",
    "brush-size-reset": "tools-size-set-to-default", "toggle-selection-outline": "view-show-selection",
}
import json
catalog = json.loads((product / "catalog/actions.json").read_text())
prefix = {"도구": "tools", "편집": "edit", "파일": "file"}
registered = {}
for slug, group, label, _, _ in catalog:
    key = plugin_ids.get(slug, f"{prefix[group]}-{slug}" if group in prefix else slug)
    if key not in rows or not rows[key][1] or key in registered:
        raise ValueError((slug, key, rows.get(key)))
    registered[key] = label
with output.open("w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["gimp_action", "source_label", "defaults_gtk", "status", "catalog_label", "source"])
    for name, (label, keys, source) in sorted(rows.items()):
        status = "registered" if name in registered else "default-key" if keys else "no-default"
        writer.writerow([name, label, " | ".join(keys), status, registered.get(name, ""), source])
