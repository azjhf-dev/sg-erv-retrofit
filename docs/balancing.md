# Airflow and Pressure Balancing

An ERV only works as designed when the two air streams are balanced (equal flow) or biased on purpose (slight positive pressure indoors for haze). Unbalanced flow either depressurises the home (pulls unfiltered air in through gaps) or wastes filtered supply air.

## Targets

- Normal mode: supply flow = exhaust flow (balanced).
- Haze mode: supply = exhaust + 10% (positive pressure bias).
- Zone airflow: see `design.md` sizing (bedroom zone 40-70 CMH; floor zone 150-250 CMH).

## What you need

- A handheld vane anemometer (S$30-60 class is fine at this accuracy), or
- A differential pressure gauge / manometer (0-250 Pa; a DIY inclined manometer also works), and
- 1-1.5 m straight 150 mm test duct sections.

## Method A: anemometer at the ports (simple, good enough)

1. Run the system with all filters and the core installed (clean). Duct resistance changes flow, so balance the real installed system, not the bench.
2. At the outdoor intake louvre, take 5 velocity readings across the duct face (centre + 4 quadrants) and average. Repeat at the exhaust louvre.
3. Flow (CMH) = average velocity (m/s) x duct area (m2) x 3600. For 150 mm duct: area = 0.0177 m2, so CMH = v x 63.6.
4. Adjust fan speeds until supply and exhaust match within 5%. Then raise supply ~10% if you want the haze bias as the new normal.
5. Re-check after the first filter change; a loading filter shifts the balance.

## Method B: pressure drop across the core (from the Garage Journal thread)

OEM cores ship with a balancing chart: differential pressure across the core ports maps to airflow. If your core comes with one:

1. Tee two pressure taps into the supply-in and supply-out ports of the core box (4 mm tube, sealed with mastic).
2. Connect the manometer between the taps.
3. Set fan speed so the measured drop matches the chart value for your target flow.
4. Repeat on the exhaust side. Done; no anemometer needed, and the chart already accounts for core resistance.

No chart? Build your own: measure flow with Method A at 4-5 fan speeds while logging the pressure drop at each, then plot your own chart for next time.

## Fan speed control mapping

EC fans take 0-10 V: 0-1 V off, 10 V full. Record the voltage that produces your target flows:

| Setting | Supply fan V | Exhaust fan V | Notes |
|---|---|---|---|
| Idle (night) | e.g. 3.5 | e.g. 3.5 | quiet, ~50% flow |
| Balanced normal | | | from Method A/B |
| Boost (CO2 > 1000 ppm) | | | from Method A/B |
| Haze positive pressure | normal + 10% | normal | |

Fill this table during commissioning and tape it inside the core box lid.

## Common mistakes

- Balancing without filters installed, then wondering why flow dropped.
- Flex duct pulled at less than full stretch: adds big resistance and noise.
- Chasing exact balance with a cheap anemometer: get within 5% and move on.
- Forgetting that kitchen hoods and bathroom exhausts unbalance the whole-house picture. When the kitchen hood runs, the ERV sees negative pressure; that is what the backdraft dampers and positive bias are for.
