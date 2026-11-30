# Volejbalový vánoční večírek 2026 – galerie

Statická webová galerie (koláž + prezentace) z večírku 27. 11. 2026, publikovaná přes GitHub Pages.

## Ovládání
- Kliknutím na fotku se zvětší; tlačítko **▶ Prezentace** (nebo mezerník) spustí prezentaci od této fotky, 4 s na fotku, s prolínáním.
- `←` `→` listování, `+` / `−` rychlost (2–10 s), `f` celá obrazovka, `Esc` zavřít. Na mobilu se listuje tahem prstu.
- Pořadí fotek v koláži se při každém načtení stránky zamíchá; prezentace jde popořadě podle koláže.

## Struktura
- `index.html` – stránka (vše v jednom souboru, bez závislostí kromě písma z Google Fonts)
- `photos.js` – seznam fotek (generuje skript)
- `img/full/` – fotky pro prezentaci (delší strana 2000 px)
- `img/thumb/` – náhledy do koláže (delší strana 800 px)
- `robots.txt` + `<meta name="robots">` – zákaz indexování vyhledávači
- `tools/process.py` – příprava fotek z originálů (otočení podle EXIF, srovnání, ořez, zmenšení; EXIF včetně GPS se do webových verzí nepřenáší)

## Přidání nebo změna fotek
```bash
pip install pillow
python3 tools/process.py /cesta/k/originalum .
```
V hlavičce skriptu jsou seznamy `EXCLUDE` (vyřazené fotky), `ROTATE` (srovnání) a `CROP` (ořezy).
Pak změny commitnout a pushnout – GitHub Pages se za minutu aktualizují.

## Lokální náhled
Stačí otevřít `index.html` v prohlížeči.
