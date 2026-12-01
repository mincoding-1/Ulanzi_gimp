"""Check the integrated update against the exact delivered 0.5.0 beta package."""
import argparse
import hashlib
import json
from pathlib import Path
import runpy

FOLDER = "com.ulanzi.ulanzigimp.ulanziPlugin"
UUID = "com.ulanzi.ulanzistudio.ulanzigimp"
BASE = "84d5109af2ce0686854945362c46a261f4e740e8f0445eb1603ad3cda8506272"
OLD_COUNT = 96
NEW = ("open-toolbox", "open-brushes-panel", "open-gradients-panel", "open-patterns-panel",
       "zoom-6-25", "zoom-12-5", "zoom-800", "zoom-1600", "revert-zoom", "reset-view-orientation",
       "offset-filter", "reshow-last-filter", "repeat-last-filter", "image-properties",
       "open-as-link-layer", "merge-visible-layers", "selection-from-path", "last-tool",
       "previous-swatch-color", "next-swatch-color", "cut-and-float", "anchor-floating",
       "show-in-file-manager")
read_archive = runpy.run_path(str(Path(__file__).with_name("check-zip.py")))["read_archive"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(baseline, updated):
    require(hashlib.sha256(baseline.read_bytes()).hexdigest() == BASE, "Unexpected baseline ZIP")
    before, after = read_archive(baseline), read_archive(updated)
    manifest = f"{FOLDER}/manifest.json"
    catalog = f"{FOLDER}/catalog/actions.json"
    action_map = f"{FOLDER}/plugin/actions.js"
    old, new = json.loads(before[manifest]), json.loads(after[manifest])
    old_actions, new_actions = old.pop("Actions"), new.pop("Actions")
    require(old.pop("Version") == "0.5.0" and new.pop("Version") == "0.6.0", "Unexpected versions")
    require(old == new and new["UUID"] == UUID, "Plugin manifest identity/properties changed")
    require(len(old_actions) == OLD_COUNT and len(new_actions) == OLD_COUNT + len(NEW),
            "Unexpected action counts")
    require(new_actions[:OLD_COUNT] == old_actions, "Existing manifest actions changed")
    require([a["UUID"] for a in new_actions[OLD_COUNT:]] == [f"{UUID}.{s}" for s in NEW],
            "Unexpected newly registered actions")
    old_rows, new_rows = json.loads(before[catalog]), json.loads(after[catalog])
    require(len(old_rows) == OLD_COUNT and new_rows[:OLD_COUNT] == old_rows, "Existing catalog rows changed")
    require([row[0] for row in new_rows[OLD_COUNT:]] == list(NEW), "Unexpected new catalog rows")
    require(set(after) - set(before) == {f"{FOLDER}/resources/{slug}.png" for slug in NEW},
            "Unexpected package additions")
    for name, content in before.items():
        require(name in after, f"Missing existing file: {name}")
        if name not in {manifest, catalog, action_map}:
            require(after[name] == content, f"Existing file changed: {name}")
    print(f"Same plugin identity, existing {OLD_COUNT} action objects and catalog rows, "
          f"resources and runtime; exactly {len(NEW)} additions.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("updated", type=Path)
    args = parser.parse_args()
    check(args.baseline, args.updated)
