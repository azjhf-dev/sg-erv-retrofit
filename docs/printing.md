# Printable Parts (Bambu Lab P2S)

All parts are generated parametrically by `cad/generate_parts.py`; STL and 3MF outputs are in `cad/stl/` and `cad/3mf/`. Everything fits the P2S 256 mm bed. Regenerate with different parameters by editing the `PARAMS` block at the top of the script.

## Material

- PETG for all indoor parts. ASA for anything sun-exposed (external louvre-adjacent parts).
- Never PLA: roof spaces and sun-warmed walls exceed its creep threshold, and humid heat kills it over months.

## Parts

| Part | Files | Qty per zone | Filament | Notes |
|---|---|---|---|---|
| Duct reducer 150-100 | `duct-reducer-150-100.stl/.3mf` | 4 | ~95 g each | Print upright, no supports. Duct tape or clamp over the grip ribs. |
| Door louvre vent, front | `door-louvre-vent-front.stl/.3mf` | per door | ~245 g | Flat on bed, no supports. 45-degree louvres block sight lines. |
| Door louvre vent, back | `door-louvre-vent-back.stl/.3mf` | per door | ~245 g | Mirrored half; pair with front through a 176 mm door cutout, 8x M4 bolts. |
| Backdraft damper ring | `backdraft-damper-ring-150.stl/.3mf` | 2 | ~89 g | Upright. Axle holes take a 3 mm pin. |
| Backdraft damper flap | `backdraft-damper-flap-150.stl/.3mf` | 2 | ~51 g | Flat. Weight bead self-seals at zero flow. Pin with M3 screw or 3 mm wire. |
| Filter cassette base | `filter-cassette-base-200.stl/.3mf` | 1 | ~93 g | Grid side supports the MERV-13 pad against flow. |
| Filter cassette clamp | `filter-cassette-clamp-200.stl/.3mf` | 1 | ~64 g | Sandwiches a cut-to-size 200x200 pad; 8x M4. |
| Mesh ring, recessed | `mesh-ring-150-recessed.stl/.3mf` | 2 | ~13 g | Mesh sits in the recess; clamps over duct end with the flat ring. |
| Mesh ring, flat | `mesh-ring-150-flat.stl/.3mf` | 2 | ~20 g | 6x M3 per pair. |

## Print settings (P2S, 0.4 nozzle)

| Setting | Value |
|---|---|
| Layer height | 0.2 mm |
| Walls | 4 perimeters (water/air sealing matters) |
| Top/bottom | 5 layers |
| Infill | 25% gyroid |
| Supports | None needed for any part |
| Brim | 5 mm on the tall reducer only |

## Sealing printed joints

Printed parts are not airtight by default at layer boundaries. For duct joints: wrap with foil HVAC tape or run a bead of neutral-cure silicone on the mating faces. The door vents and mesh rings do not need sealing.

## Assembly order per zone

1. Print everything (about 2 kg PETG, roughly 60-70 print hours across 5-6 plates).
2. Build the core box (plywood/aluminium composite, insulated) around the enthalpy core with the drain pan under the exhaust-side half.
3. Fit the filter cassette on the fresh-air inlet of the core box.
4. Fans: supply fan after the filter cassette (push through core), exhaust fan after the core (pull). Follow your fan datasheet if it says otherwise.
5. Reducers wherever 150 mm trunk meets 100 mm room drops.
6. Backdraft dampers on both external lines, flap opening outward on exhaust, inward on intake.
7. Mesh rings on both external louvres.
8. Door vents on each bedroom door (or check the under-door gap first: a clear 15-20 mm gap can replace the vent for small rooms).
