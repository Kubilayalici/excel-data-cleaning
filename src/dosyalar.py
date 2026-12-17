from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "processed"
OUT = ROOT / "outputs"
for folder in (RAW, CLEAN, OUT):
    folder.mkdir(parents=True, exist_ok=True)


def save(path, header, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def report(stats):
    text = json.dumps(stats, ensure_ascii=False, indent=2)
    (OUT / "ozet.json").write_text(text + "\n", encoding="utf-8")
    print(text)
