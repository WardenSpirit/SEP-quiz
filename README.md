# SEP-quiz

Kvíz v terminálu s otázkami z přednáškových slidů předmětu SEP (A4M33SEP) (kromě 7. přednášky, "Construction fullstack").

Slidy nejsou součástí repozitáře. U každé otázky je uvedené číslo slidu, tedy číslo stránky v PDF.

## Spuštění

Stačí Python 3.10 nebo novější, žádné další závislosti.

```sh
python3 kviz.py
```

| Přepínač | Význam |
|---|---|
| `-p`, `--prednaska ČÍSLO…` | jen otázky z daných přednášek, např. `-p 3 5` |
| `-n`, `--pocet N` | počet otázek (výchozí: všechny vybrané) |
| `-x`, `--chyby` | jen otázky s naposledy špatnou odpovědí |
| `-u`, `--nove` | jen otázky, které ještě nepadly |
| `--prehled` | vypíše úspěšnost po přednáškách a skončí |

Odpovídá se písmenem možnosti, `?` znamená „nevím“ (počítá se jako chyba) a `q` kvíz ukončí. Statistiky se ukládají jen lokálně do `.kviz_stats.json`.

## Chyby a návrhy

Chybné/divné otázky nahlaste prosím přes [issue](https://github.com/WardenSpirit/SEP-quiz/issues). Někdy stačí jen uvést číslo/čísla. Pull requesty nepřijímám.
