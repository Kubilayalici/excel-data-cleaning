"""Aralık 2026 için örnek mağaza işlemleri üretir."""

import random
from datetime import date
from dosyalar import RAW, save

SEED = 202601
PRODUCTS = ["USB Kablo", "Kulaklık", "Adaptör", "Mouse", "Klavye", "Monitör"]
FIELDS = ["siparis_id", "tarih", "urun", "tutar_tl"]


def generate():
    rng = random.Random(SEED)
    missing = {1002, 1007} | set(rng.sample(range(1100, 1961), 22))
    sample = {
        1002: ("02/12/2026", "USB KABLO", ""),
        1041: ("05/12/2026", "kulaklık", "164,00"),
        1042: ("2026-12-06", "ADAPTÖR", "319.5"),
        1007: ("07.12.2026", "MOUSE", ""),
    }
    orders = []
    for number in range(1001, 1961):
        day = date(2026, 12, rng.randint(1, 31))
        stamp = day.strftime(rng.choice(["%d.%m.%Y", "%Y-%m-%d", "%d/%m/%Y"]))
        name = rng.choice(PRODUCTS)
        name = rng.choice([name.upper(), name.lower(), " " + name + " "])
        price = f"{rng.randint(1000, 250000) / 100:.2f}"
        if rng.random() < 0.5:
            price = price.replace(".", ",")
        fields = sample.get(number, (stamp, name, "" if number in missing else price))
        orders.append([f"S-{number}", *fields])
    eligible = [row for row in orders if row[-1] and row[0] != "S-1041"]
    orders.extend([orders[40]] + rng.sample(eligible, 39))
    rng.shuffle(orders)
    save(RAW / "satis.csv", FIELDS, orders)


if __name__ == "__main__":
    generate()
