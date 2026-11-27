# Bill of Materials (per zone, ~350 CMH)

All prices in SGD. USD converted at ~1 USD = 1.34 SGD (check current rates; marked ~). Items marked (E) are estimates without a live source, verify before buying. Design only; nothing purchased.

## Core parts

| # | Part | Spec | Est. SGD | Source |
|---|---|---|---|---|
| 1 | Enthalpy core | Washable polymer membrane, anti-mildew, 99% airtightness class, 350 CMH class | ~135-270 | [Made-in-China OEM listing, US$100-200](https://bailijie-ep.en.made-in-china.com/product/SfKpZwMEGNcF/China-Heat-Recovery-Ventilator-Recuperator-Core-Air-Enthalpy-Erv-Hrv-Heat-Exchanger-Core-Unit-Heat-Air-to-Fresh-Air-Exchanger-Core.html); Taobao search "全热交换芯 可水洗" |
| 2 | EC inline fan x2 | 6 in / 150 mm, EC motor, 0-10 V or PWM speed input, 350+ CMH free air | ~460 | [AC Infinity Cloudline T6, US$169 each](https://acinfinity.com/cloudline-t6-quiet-inline-fan-6-with-temperature-humidity-vpd-controller/) (~S$230); cheaper EC inline fans on Taobao (E) |
| 3 | MERV-13 filter media | Cut-to-size pad, 200x200 per cassette change | ~40 / year (E) | Lazada/Shopee "MERV 13 filter sheet" |
| 4 | Insulated flex duct 150 mm | 10 m, foil-faced | ~120 (E) | Local hardware / Lazada |
| 5 | Insulated flex duct 100 mm | 10 m for room drops | ~60 (E) | Local hardware / Lazada |
| 6 | Weather louvre 150 mm x2 | Aluminium, rain hood, hooded | ~50 (E) | Local hardware |
| 7 | Insect mesh | Stainless or fibreglass, <1 mm aperture (dengue) | ~10 (E) | Local hardware |
| 8 | Core box | Plywood or aluminium composite panel + 10 mm foil insulation, drain pan | ~80 (E) | Local |
| 9 | Duct mastic + foil tape + brackets | | ~60 (E) | Local hardware |
| 10 | M4/M3 bolts, nuts, 3 mm damper pin | | ~15 (E) | Local hardware |

Core-parts subtotal: ~S$970-1,100

## Controls (option B, recommended)

| # | Part | Spec | Est. SGD | Source |
|---|---|---|---|---|
| 11 | ESP32 dev board | Any ESP32-WROOM | ~10 (E) | Shopee/Lazada |
| 12 | CO2 sensor | Sensirion SCD40/SCD41 (NDIR) | ~25 (E) | Shopee/Lazada |
| 13 | PWM-to-0-10 V converter x2 | Or 0-10 V DAC module | ~15 (E) | Shopee/Lazada |
| 14 | 12 V/5 V PSU + buck | DIN or board mount | ~20 (E) | Shopee/Lazada |
| 15 | PM2.5 sensor (optional, haze mode) | Plantower PMS5003 | ~25 (E) | Shopee/Lazada |

Controls subtotal: ~S$70-95

## Printed parts

| # | Part | Filament (PETG) | Cost |
|---|---|---|---|
| 16 | Duct reducer 150-100 x4 | ~95 g each | ~S$15 |
| 17 | Door louvre vents (pairs) x5 | ~245 g each half | ~S$35 |
| 18 | Backdraft damper ring + flap x2 | ~140 g per set | ~S$10 |
| 19 | Filter cassette pair | ~160 g | ~S$6 |
| 20 | Mesh clamp ring pairs x2 | ~33 g per pair | ~S$3 |

Print subtotal: ~S$70 (about 2 kg PETG at S$35/kg (E))

## Electrical (not DIY)

| # | Item | Est. SGD |
|---|---|---|
| 21 | Dedicated point/isolator by EMA licensed electrician (LEW) | ~150-300 (E) |

## Totals

| Scope | SGD |
|---|---|
| One zone, all-in (core parts + controls + prints + electrician) | ~1,250-1,550 |
| Three zones (per-floor terrace retrofit) | ~3,750-4,650 |
| Optional: Aranet4 CO2 monitor x2-3 for verification | ~350 each (E) |

Reference points: a branded Panasonic 350 CMH class ERV runs ~S$3,000 per unit before installation ([source thread](https://www.reddit.com/r/askSingapore/comments/1ty96ak/feasibility_for_erv_in_singapore/)), and a contractor install of one unit in a 5-room HDB was quoted at S$5,000-6,000 ([source video](https://youtu.be/nsQv3r5emto)). Three DIY zones cost about the same as one branded unit installed.

## Running cost

EC fans at balancing speed draw roughly 10-40 W each. Budget ~60 W per zone continuous: 3 zones x 60 W x 24 h x 30 days = ~130 kWh/month, roughly S$40/month at ~S$0.30/kWh (tariff approximate (E)). Filter media ~S$40/year per zone, core washable.
