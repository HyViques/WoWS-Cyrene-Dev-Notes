"""Read-only WoWS archive inventory and comparison. Python 3.9+, standard library."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

def inspect(path):
    files, warnings = {}, []
    with ZipFile(path) as archive:
        for item in archive.infolist():
            if item.is_dir():
                continue
            name = item.filename.replace("\\", "/")
            key = name.casefold()
            if any(part in ("", ".", "..") or ":" in part for part in key.split("/")):
                warnings.append(["check path", name])
            if key in files:
                raise ValueError("Duplicate or case collision: " + repr(name))
            if key.split("/")[-1] in ("assets.bin", "gameparams.data") or key.endswith((".idx", ".pkg")):
                warnings.append(["review global resource", name])
            if key.startswith(("content/gameplay/", "particles/", "content/particles/")):
                warnings.append(["review shared path", name])
            if key.endswith((".exe", ".dll", ".cmd", ".bat", ".ps1", ".py")):
                warnings.append(["executable or script", name])
            sha = hashlib.sha256()
            with archive.open(item) as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    sha.update(chunk)
            files[key] = (name, sha.hexdigest())
    return files, {"archive": Path(path).name, "count": len(files), "review": warnings}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base")
    parser.add_argument("candidate", nargs="?")
    parser.add_argument("--manifest", action="store_true")
    args = parser.parse_args()
    old, summary = inspect(args.base)
    report = {"base": summary}
    if args.manifest:
        report["base"]["sha256"] = dict(old.values())
    if args.candidate:
        new, report["candidate"] = inspect(args.candidate)
        if args.manifest:
            report["candidate"]["sha256"] = dict(new.values())
        report["added"] = sorted(new[k][0] for k in new.keys() - old.keys())
        report["removed"] = sorted(old[k][0] for k in old.keys() - new.keys())
        report["changed"] = sorted(new[k][0] for k in old.keys() & new.keys() if new[k] != old[k])
    print(json.dumps(report, ensure_ascii=True, indent=2))

if __name__ == "__main__":
    main()
