"""python src/temizle.py — Eksik tutarı sıfır saymadan tekilleştirir."""

from datetime import datetime
from decimal import Decimal
from dosyalar import RAW, CLEAN, OUT, read, save, report
from veri_uret import FIELDS, PRODUCTS


def parse_day(value):
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(value.strip(), fmt).date().isoformat()
        except ValueError:
            continue
    raise ValueError(f"Geçersiz tarih {value!r}")


def key(text):
    return " ".join(text.split()).replace("İ", "i").replace("ı", "i").casefold()


def main():
    products = {key(p): p for p in PRODUCTS}
    rows = read(RAW / "satis.csv")
    unique, duplicates, missing = {}, [], []
    for line, item in enumerate(rows, 2):
        order, day, name, price = (item[k].strip() for k in FIELDS)
        if not order:
            raise ValueError(f"Sipariş kodu eksik, satır {line}")
        amount = "" if not price else format(Decimal(price.replace(",", ".")), ".2f")
        record = [order, parse_day(day), products[key(name)], amount]
        if order in unique:
            if unique[order] != record:
                raise ValueError(f"Çelişkili sipariş {order}")
            duplicates.append([line, *record])
            continue
        unique[order] = record
        if not amount:
            missing.append([line, *record])
    clean = [unique[k] for k in sorted(unique)]
    save(
        CLEAN / "tekil.csv",
        FIELDS + ["durum"],
        [r + ["Uygun" if r[-1] else "Eksik tutar"] for r in clean],
    )
    for label, items in [("mukerrer", duplicates), ("eksik", missing)]:
        save(OUT / f"{label}.csv", ["csv_satiri", *FIELDS], items)
    report(
        dict(
            ham=len(rows),
            mukerrer=len(duplicates),
            eksik=len(missing),
            tekil=len(clean),
        )
    )


if __name__ == "__main__":
    main()
