# Design: Tropical ERV Retrofit

A balanced energy-recovery ventilator built from a washable enthalpy core and two EC inline fans, adapted from the Garage Journal "$300 HRV retrofit" approach for Singapore's hot, humid, haze-prone climate.

## Why not just an air purifier

A purifier recirculates the same room air. It removes particles but cannot remove CO2, which is a gas. Two sleeping adults add roughly 180 L of CO2 to a 40 m3 bedroom over 8 hours; sealed aircon bedrooms in Singapore regularly measure 2,000-4,000 ppm by morning, and sleep quality degrades measurably above ~1,000 ppm. The only fixes are replacing the air (ventilation) or nothing. An ERV replaces the air and hands about 60-70% of the cooling and moisture load back through the enthalpy core, so the aircon does not pay full price for every cubic metre of fresh air.

## What an ERV does not do in Singapore

It does not dehumidify. The core transfers roughly two thirds of the incoming moisture load to the exhaust stream; the remaining third still enters. Aircon (or a dehumidifier) remains responsible for drying. Rooms that are not cooled will sit near outdoor humidity no matter how much you ventilate. Design accordingly: ventilate the rooms that are cooled, and let the aircon finish the drying job.

## System overview (one zone)

```
        OUTSIDE                                   INSIDE
                     [ weather louvre + mesh ]
                          |
 fresh air --> [ mesh ] -> [ MERV-13 cassette ] -> [ EC fan A ] -> [ CORE ] -> rooms
                          (150 mm insulated duct, intake side)

 stale air <-- rooms <-- door louvre vents <-- hallway <-- [ CORE ] <- [ EC fan B ]
                          |
                    [ backdraft damper ]
                          |
                     [ weather louvre + mesh ] --> exhaust
```

- The core is a cross-flow enthalpy (total heat) exchanger: the two air streams pass through alternate channels separated by a water-vapour-permeable membrane. Heat and moisture cross; air, dust and CO2 do not.
- Both fans are EC (electronically commutated) inline fans, speed-controlled 0-10 V or PWM, sized for the zone airflow at the core's pressure drop.
- The fresh-air side carries the MERV-13 filter cassette, so haze particles are removed before the air reaches the core.
- Positive-pressure bias: run fan A slightly faster than fan B (~10%) so unfiltered air cannot seep in through gaps. Essential during haze.

## Singapore adaptations (vs the original cold-climate build)

| Cold-climate HRV choice | Tropical change | Reason |
|---|---|---|
| Paper enthalpy core | Washable polymer membrane core | SG humidity grows mould in paper cores; polymer cores are immersion-washable and anti-mildew rated |
| Frost/defrost management | Condensate management on the exhaust side | Cold aircon air leaving the flat can drop below dew point inside the core; core box gets a drain pan and a sloped condensate line |
| Insulate exterior ducts only | Insulate every run that crosses cooled space, vapour-sealed | At 85% RH any cold surface sweats; duct sweat drips into ceilings |
| Open windows for purge | Haze mode: recirculate/filter, positive pressure | During haze weeks windows stay shut for weeks at a time |
| No insect concern | Mesh on both external openings, sealed joints | Dengue: Aedes mosquitoes enter through any unmeshed opening |
| Any filament | PETG or ASA only | PLA creeps and softens at roof-space temperatures; ASA for anything sun-exposed |

## Sizing

Method: people-based ventilation rate (ASHRAE 62.1 residential rate, 5 L/s per person), cross-checked against ASHRAE 62.2 floor-area tables.

| Space | Occupants | Rate | Airflow |
|---|---|---|---|
| Couple bedroom (night, aircon) | 2 | 10 L/s | ~40-70 CMH |
| One floor of a large terrace | 6-10 | 30-50 L/s | ~150-250 CMH |
| Whole house, 30 occupants | 30 | 150 L/s | ~540 CMH continuous |

Practical rule for a multi-storey terrace: one 350-500 CMH zone per floor, run at half speed most of the time. This beats one large unit because inter-floor ducting in an existing terrace is invasive, and several small zones stay quiet and give redundancy.

Core sizing: pick the core whose rated flow covers the zone at 50-70% of fan maximum. Fans loaf, noise stays low, filters load slowly.

## Placement rules

1. Intake on the cleanest, shadiest wall. Never near the kitchen exhaust, bin centre, or a neighbour's smoking spot (no filter fully removes cigarette smoke).
2. Exhaust at least 1.5 m from the intake so you do not short-circuit your own stale air.
3. Weather louvres with rain hoods facing down on both openings; mesh inside both.
4. Core box mounted for access: you will open it monthly. Filters slide out without tools.
5. Keep duct runs short and straight. Every 90-degree bend costs roughly 1.5 m of straight duct in pressure.
6. Slope the exhaust duct slightly back toward the core box drain so condensate cannot pool in the duct.

## Maintenance schedule

| Item | Interval | Action |
|---|---|---|
| MERV-13 cassette pad | 2-3 months (weekly look during haze) | Replace |
| Core | 3-6 months | Remove, rinse polymer core under tap, air dry fully |
| Mesh rings | Monthly | Brush/rinse |
| Condensate drain | Monthly | Flush, check slope |
| Door vents | Quarterly | Vacuum dust |
| Fan housings | Yearly | Vacuum, check bearings by ear |

## Known limits

- No active dehumidification (see above).
- DIY cores vary in airtightness; a poor core leaks exhaust into supply. Buy cores with a stated airtightness rate (99% class) and test with incense smoke near the supply outlet on first run: any smoke smell means cross-leakage.
- This is a ventilation appliance, not a medical device. CO2 targets are comfort/performance targets, not health guarantees.
