# SG ERV Retrofit

A tropical energy-recovery ventilator you build yourself: washable enthalpy core, two EC inline fans, MERV-13 intake filtration, CO2-driven controls, and 3D-printed fittings, adapted for Singapore's heat, humidity and haze from the Garage Journal [$300 HRV retrofit](https://www.garagejournal.com/forum/threads/super-efficient-hrv-retrofit-with-smoke-filter-for-300.505161/) approach.

![duct reducer](images/duct-reducer-150-100.png)

## The problem it solves

Aircon rooms in Singapore are sealed rooms. Two sleeping adults raise a 40 m3 bedroom past 2,000-4,000 ppm CO2 by morning; sleep quality degrades above ~1,000 ppm. Air purifiers cannot fix this: they clean the same stale air, and CO2 is a gas no particle filter captures. The ERV replaces the air continuously and recovers ~60-70% of the cooling and moisture through its core, so ventilation does not double the aircon bill.

It is not a dehumidifier. See [docs/design.md](docs/design.md) for the honest limits in a tropical climate.

## Design at a glance

- One zone per floor, 350 CMH class, run at half speed: quiet, redundant, no inter-floor ducting.
- Washable polymer enthalpy core (no paper-core mould), condensate drain on the exhaust side, every cold duct surface insulated and vapour-sealed.
- Positive-pressure bias (+10% supply) keeps unfiltered air out during haze weeks; MERV-13 cassette filters the intake before the core.
- ESP32 + NDIR CO2 sensor drives both fans 0-10 V; manual full-speed override; fails to ventilate, never to off.
- Printed parts in PETG/ASA on a Bambu P2S: duct reducers, door louvre vents, backdraft dampers, filter cassette, mesh clamp rings.

![door louvre vent](images/door-louvre-vent-front.png)
![backdraft damper](images/backdraft-damper-ring-150.png)
![filter cassette](images/filter-cassette-base-200.png)

## Cost

Per zone ~S$1,250-1,550 all-in including a licensed electrician; a 3-floor terrace retrofit lands around S$3,750-4,650. A single branded 350 CMH ERV is ~S$3,000 before installation, and a contractor install was quoted at S$5,000-6,000 for one HDB flat. Full breakdown with sources: [docs/bom.md](docs/bom.md).

## Docs

| Doc | Contents |
|---|---|
| [docs/design.md](docs/design.md) | System design, SG adaptations, sizing math, placement, maintenance |
| [docs/bom.md](docs/bom.md) | Bill of materials in SGD with sources, per zone and whole house |
| [docs/balancing.md](docs/balancing.md) | Airflow balancing: anemometer and core-pressure-drop methods |
| [docs/controls.md](docs/controls.md) | Wiring, EC fan control, ESPHome CO2 automation, fail-safes |
| [docs/printing.md](docs/printing.md) | Print settings, part list, assembly order |
| [docs/safety-permits.md](docs/safety-permits.md) | BCA Qualified Person check, EMA licensed electrician, fire, dengue, insurer |

## CAD

`cad/generate_parts.py` builds every printable part parametrically (STL + 3MF):

```bash
pip install trimesh manifold3d networkx numpy
python3 cad/generate_parts.py
python3 cad/render_previews.py   # regenerates images/
```

## Safety first

- Exterior wall openings on a landed home: get a BCA Qualified Person to confirm nothing structural is affected before cutting.
- All mains wiring and fan connections: EMA Licensed Electrical Worker only.
- Mesh every external opening (dengue), hood the louvres (driving rain), drain the condensate (Legionella).
- Tell your home insurer before the works.

Details: [docs/safety-permits.md](docs/safety-permits.md). Design only; nothing here has been purchased.

## Sources and prior art

- [Super Efficient HRV retrofit with smoke filter for $300?](https://www.garagejournal.com/forum/threads/super-efficient-hrv-retrofit-with-smoke-filter-for-300.505161/) - EC fan retrofit and core-pressure balancing method this design adapts.
- [DIY ERV installation in my 5-room HDB](https://youtu.be/nsQv3r5emto) - Singapore HDB install, costs and permit lessons.
- [r/askSingapore: feasibility for ERV in Singapore](https://www.reddit.com/r/askSingapore/comments/1ty96ak/feasibility_for_erv_in_singapore/) - SG pricing (~S$3k unit), CO2 measurements, insurance flag.
- [r/DIY: Panasonic Intelli-Balance 100 install](https://www.reddit.com/r/DIY/comments/1eyx5l2/) - CO2 results (1,200-1,400 to ~600 ppm), duct sizing lessons.
- [OpenERV](https://www.openerv.ca/source-code) - open-source ERV project (cold climate, good controls reference).
- Sizing method: [ASHRAE 62.2](https://hvac-blog.acca.org/2016-update-ashrae-62-2/) table cross-checked with the 62.1 per-person rate; Singapore's SS 553 tracks ASHRAE rates.

## License

MIT. See [LICENSE](LICENSE).
