"""Check two plugin ZIPs for identical file contents and extract the candidate safely."""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import stat
import zipfile

FOLDER = "com.ulanzi.ulanzigimp.ulanziPlugin"


def read_archive(zip_path):
    files = {}
    with zipfile.ZipFile(zip_path) as archive:
        for member in archive.infolist():
            name = member.filename
            parts = PurePosixPath(name).parts
            if (not parts or len(parts) < 2 or parts[0] != FOLDER
                    or "/".join(parts) != name or ".." in parts or "\\" in name
                    or ":" in name or member.is_dir() or name in files
                    or stat.S_ISLNK(member.external_attr >> 16)):
                raise ValueError(f"Unsafe or duplicate ZIP entry: {name}")
            files[name] = archive.read(member)
    if not files:
        raise ValueError("Empty ZIP")
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("regenerated", type=Path)
    parser.add_argument("extract_to", type=Path, help="new directory")
    args = parser.parse_args()
    if args.candidate.samefile(args.regenerated):
        parser.error("Candidate and regenerated archive must be separate files")
    candidate = read_archive(args.candidate)
    if candidate != read_archive(args.regenerated):
        raise ValueError("Archive file paths or bytes differ")
    args.extract_to.mkdir()
    for name, content in sorted(candidate.items()):
        path = args.extract_to / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        print(hashlib.sha256(content).hexdigest(), name)
    print(f"{len(candidate)} file paths and contents match.")


if __name__ == "__main__":
    main()
