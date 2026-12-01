"""Build the Windows plugin ZIP from local source and an immutable SDK Git object."""
import argparse
import io
import json
from pathlib import Path
import re
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FOLDER = "com.ulanzi.ulanzigimp.ulanziPlugin"
PLUGIN = "com.ulanzi.ulanzistudio.ulanzigimp"
SDK_COMMIT = "79de0b0b087546e684afd23f97223f7a7bc392da"
SDK_JS = ("constants", "eventEmitter", "timers", "utils", "ulanziApi")
ICONS = {"도구": "tool", "선택": "select", "편집": "edit",
         "보기": "view", "파일": "file", "레이어": "layer", "색상": "color",
         "브러시": "brush", "패널": "panel", "필터": "filter"}
NEW_KEY_STRINGS = frozenset(("[", "]", "Shift+,", "Shift+.", "PgUp", "PgDown", "\\",
                            "Ctrl+Alt+O", "Ctrl+Alt+V", "Ctrl+,", "Ctrl+.", "Ctrl+;",
                            "Delete", "Home", "End", "F11",
                            "Shift+[", "Shift+]", "Ctrl+Shift+,", "Ctrl+Shift+.", "/",
                            "`", "Alt+Enter", "Ctrl+Alt+Shift+O", "Ctrl+Alt+F"))
WARNINGS = {
    "clear-selected-pixels": "Delete · 선택이 없으면 활성 레이어나 마스크 전체의 픽셀이 지워질 수 있습니다.",
    "repeat-last-filter": "Ctrl+F · 마지막 설정으로 필터를 즉시 적용합니다.",
    "cut-and-float": "Ctrl+Shift+L · 선택 픽셀을 즉시 잘라내어 띄웁니다.",
    "anchor-floating": "Ctrl+H · 떠 있는 내용을 연결된 대상에 즉시 합칩니다.",
}


def files(sdk):
    data = (ROOT / "catalog/actions.json").read_bytes()
    catalog = json.loads(data)
    actions, hotkeys, names = [], {}, set()
    if not isinstance(catalog, list) or len(catalog) != 119:
        raise ValueError("Expected exactly 119 action rows")
    for row in catalog:
        if not isinstance(row, list) or len(row) != 5 or not all(
            isinstance(value, str) and value.strip() for value in row
        ):
            raise ValueError(f"Invalid action row: {row!r}")
        slug, group, title, gimp_key, request = row
        uuid = f"{PLUGIN}.{slug}"
        name = f"{group} · {title}"
        if (not re.fullmatch("[a-z]+(?:-[a-z0-9]+)*", slug)
                or group not in ICONS or uuid in hotkeys or name in names
                or (request not in NEW_KEY_STRINGS
                    and not re.fullmatch(r"(?:Ctrl\+)?(?:Shift\+)?[A-Z0-9=\-]", request))):
            raise ValueError(f"Invalid or duplicate action: {row!r}")
        icon = f"resources/{slug}.png"
        actions.append({
            "UUID": uuid, "Name": name, "Icon": icon,
            "Tooltip": WARNINGS.get(slug, f"GIMP 3.2.2: {gimp_key}"),
            "Controllers": ["Keypad"], "Devices": ["D200H"],
            "SupportedInMultiActions": False,
            "States": [{"Name": title, "Image": icon}],
        })
        hotkeys[uuid] = request
        names.add(name)
    manifest = {
        "Author": "Ulanzi_gimp", "Name": "Ulanzi_gimp",
        "Description": "GIMP 3.2.2 기본 단축키 · D200H",
        "Icon": "resources/gimp.png", "CategoryIcon": "resources/gimp.png",
        "Category": "Ulanzi_gimp", "Version": "0.6.0",
        "UUID": PLUGIN, "Type": "JavaScript", "CodePath": "plugin/app.html",
        "OS": [{"Platform": "windows", "MinimumVersion": "10"}],
        "Actions": actions,
    }
    yield "manifest.json", (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    yield "catalog/actions.json", data
    yield "plugin/actions.js", (
        f"const gimpPluginId = {json.dumps(PLUGIN)};\n"
        f"const gimpHotkeys = new Map({json.dumps(list(hotkeys.items()))});\n"
    ).encode()
    for name in ("plugin/app.html", "plugin/app.js", "resources/gimp.png",
                 *(action["Icon"] for action in actions)):
        yield name, (ROOT / name).read_bytes()
    for name in ("LICENSE", *(f"js/{stem}.js" for stem in SDK_JS)):
        payload = subprocess.check_output(
            ["git", "-C", sdk, "show", f"{SDK_COMMIT}:{name}"],
        )
        yield f"libs/{name}", payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sdk", required=True, type=Path, help="local common-html Git checkout")
    parser.add_argument("--output", required=True, type=Path, help="new ZIP in an existing directory")
    args = parser.parse_args()
    if args.output.suffix != ".zip":
        parser.error("--output must end in .zip")
    image = io.BytesIO()
    with zipfile.ZipFile(image, "w") as archive:
        for name, content in files(args.sdk):
            member = zipfile.ZipInfo(f"{FOLDER}/{name}")
            archive.writestr(member, content, compress_type=zipfile.ZIP_DEFLATED)
    with args.output.open("xb") as output:
        output.write(image.getbuffer())


if __name__ == "__main__":
    main()
