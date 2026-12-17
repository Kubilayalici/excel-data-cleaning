# Sales Data Cleaning (Excel + Python)

A messy export of 1,000 store orders, the kind that comes out of an e-commerce panel or is pasted together by hand, turned into a clean table that can be summed and analysed without surprises.

![Preview](images/preview.png)

## The problems in the raw file

`data/raw/satis.csv` (synthetic, December 2026):

- the same order appears more than once
- dates in three formats: `2026-12-29`, `21.12.2026`, `21/12/2026`
- amounts with comma or dot decimals (`"287,81"`, `2178.61`)
- product names with different case and spacing (`MOUSE`, `mouse `, `Mouse`)
- some orders have no amount

## What the cleaning does

| Step | Result |
|---|---|
| Duplicate orders removed (same order ID and same content) | **40** rows |
| Missing amounts kept and flagged as `Eksik tutar`, not counted as 0 | **24** rows |
| Dates converted to `YYYY-MM-DD`, amounts to 2-decimal numbers, product names to one spelling | all rows |
| Unique orders left | **960** of 1,000 |

If the same order ID appears with different content, the script stops instead of guessing which row is right.

## Files

- `outputs/veri-temizleme.xlsx`: Excel version. Raw sheet, cleaned sheet and a summary sheet built with formulas, so the counts update if rows change.
- `data/processed/tekil.csv`: cleaned orders with a status column
- `outputs/mukerrer.csv`, `outputs/eksik.csv`: removed duplicates and orders with missing amounts, with the original CSV line numbers for checking
- `outputs/ozet.json`: counts
- `src/temizle.py`: cleaning rules; `src/veri_uret.py`: generates the sample data (fixed seed)

## Run

Python 3.10+, standard library only.

```bash
python run.py          # clean data/raw/satis.csv
python run.py --demo   # regenerate the sample file and check the counts above
```

To clean your own file, replace `data/raw/satis.csv` with a CSV that has the columns `siparis_id, tarih, urun, tutar_tl`.
