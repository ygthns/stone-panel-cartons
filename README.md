# Stone panel carton calculator

[English](#one-millimetre-two-cartons) · [Türkçe](#tr)

## One millimetre, two cartons

A quote form rounds two wall strips to **0.20 m²**. One takes five panel faces by area and the other takes six. If a carton holds five, the second strip crosses a whole-carton boundary. This command-line example keeps square millimetres until the count is final.

| Strip in mm | Exact area in mm² | Pieces by area | Whole cartons | Extra whole pieces |
| --- | ---: | ---: | ---: | ---: |
| 1,400 × 140 | 196,000 | 5 | 1 | 0 |
| 1,401 × 140 | 196,140 | 6 | 2 | 4 |

The default example uses the [Marmix Sonic Leylak catalogue entry](https://www.marmix.com.tr/en/sonic-leylak.html). The piece measures 2 × 14 × 28 cm. We use the 14 × 28 cm face and five pieces per carton. The thickness and the shipping box dimensions play no part in face coverage. All wall dimensions below are fictional.

### Try it with Python 3.9 or later

The program uses the standard library and reads only its arguments. Run these commands from the directory containing `cartons.py`.

```sh
python3 cartons.py 1400 140 --unit mm
python3 cartons.py 1401 140 --unit mm
python3 cartons.py 320 260 --unit cm --opening 90 210 --opening 100 80
```

The third command models a wall with one door and one window. Here is its JSON output.

```json
{"gross_mm2": 8320000, "net_mm2": 5630000, "pieces": 144, "cartons": 29, "extra_pieces": 1}
```

1. Compute the gross wall area in mm² and subtract the two openings. The net area is 5,630,000 mm².
2. Divide by 39,200 mm² per face and round up once to 144 pieces.
3. Divide by five and round up to 29 cartons. Those cartons contain 145 pieces, leaving one above the nominal count.

Use `--unit cm` or `--unit mm` for the wall and every opening. Repeat `--opening WIDTH HEIGHT` for separate rectangles. Override the defaults for other panels with `--face-mm 120 120 --pack 4`. Panel dimensions always use millimetres. The CLI accepts positive whole numbers and returns status 2 for invalid input.

**Limits.** This is an area estimate for one wall. Because openings have no coordinates, check that they are separate and fit together. The calculator assumes full use of each face. Offcuts, joints, pattern alignment and site allowances need a separate layout review. Confirm current packing details with the supplier before ordering.

### Test the calculation

```sh
python3 -B -m unittest -v
```

Tests cover the one-millimetre boundary, equivalent units, deductions, carton capacity, invalid inputs and the JSON interface.

<a id="tr"></a>
## Türkçe · Taş panel kutu hesabı

[Marmix Sonic Leylak ürün sayfasında](https://www.marmix.com.tr/sonic-leylak.html) panel yüzeyi 14 × 28 cm, kutu içeriği beş parça olarak veriliyor. Hesapta duvar ve boşluk ölçülerini milimetreye çevirip alanı tam sayı olarak saklıyoruz. Böylece ekranda ikisi de **0,20 m²** görünen 1.400 × 140 mm ile 1.401 × 140 mm örneklerinin sırasıyla bir ve iki kutu gerektirdiğini görebilirsiniz.

```sh
python3 cartons.py 320 260 --unit cm --opening 90 210 --opening 100 80
```

Bu kurgusal örnekte kapı ve pencere düşülünce 5,63 m² kalır. Alan hesabıyla 144 parça, yani 29 tam kutu gerekir. Bir parça fazla kalır. Duvar ve boşlukları aynı birimle girin. Özel panel için `--face-mm` ile yüzey ölçülerini milimetre cinsinden, `--pack` ile kutudaki parça adedini girin.

Boşlukların çakışmadığını ayrıca kontrol edin. Kesim, derz, desen yönü ve fire miktarı uygulama planına bağlıdır. Sipariş öncesi ambalaj bilgilerini doğrulayın.

---

Prepared for Marmix Natural Stone with AI assistance as an educational example.
