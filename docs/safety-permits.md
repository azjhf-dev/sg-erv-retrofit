# Safety, Permits and Compliance (Singapore)

This is a design document, not professional engineering advice. Confirm your specific case with the professionals named below before cutting anything.

## Landed property (this design's target)

- Exterior wall openings: on a landed house, small non-structural openings (a 150-200 mm duct core hole through a non-structural wall section) are generally minor works, but if the opening touches any structural element (beam, column, load-bearing wall, RC structure), engage a BCA Qualified Person (PE or registered architect) to check before cutting. When in doubt, ask the QP first; a 30-minute consult is cheap next to a structural mistake.
- No HDB rules apply (HDB renovation permits, 2.4 m ceiling clearance rule and registered-contractor requirements apply to flats only).
- Inform your home insurer in writing before the works. A Reddit thread on ERVs in BTO flagged fire-safety rating and insurance impact; for landed homes the process is simpler but the notification habit is the same.

## HDB flats (if you adapt this design)

- Duct-sized holes through walls need an HDB renovation permit and an HDB-registered renovation contractor.
- Door vents and unit mounting screws are no-permit work.
- False-ceiling concealment must preserve 2.4 m floor clearance.
- The [source video](https://youtu.be/nsQv3r5emto) shows a no-wall-penetration HDB variant: intake via toilet window with an acrylic panel, exhaust released into the kitchen.

## Electrical

- All new fixed wiring and fan connections: EMA Licensed Electrical Worker only.
- Each zone on its own RCBO-protected point; fans earthed.
- ELV control wiring (0-10 V, I2C sensors) is DIY-appropriate, kept segregated from mains.

## Fire

- Use metal or fire-rated duct where a run penetrates any compartment wall/floor.
- Keep flex duct away from downlights and heat sources.
- Do not route the exhaust through escape corridors or stairwells.

## Health and environment

- Mesh every external opening (<1 mm aperture) against mosquitoes; dengue is endemic. Inspect and clean monthly.
- Rain hoods on external louvres; SG driving rain is horizontal.
- Condensate: the exhaust side carries cold aircon air and can condense inside the core box. Every unit needs a drain pan with a trapped drain line to a waste point, and the drain flushed monthly (stagnant condensate is a Legionella risk if aerosolised; keep it drained, not pooled).
- Mould: washable polymer core on a 3-6 month rinse cycle, filter changes on schedule, no uninsulated cold duct surfaces in humid space.
- Intake placement: never near a smoking area, kitchen exhaust, bin centre or car porch. Cigarette smoke cannot be filtered out completely.
- CO2 targets here are comfort/performance targets. This is not a medical device.

## Noise and neighbours

- Keep the external louvres away from the neighbour's bedroom windows.
- At night, run the quiet (idle) speed; a well-balanced 150 mm EC system is ~25-35 dB at 1 m.

## Liability note

You are building a ventilation appliance for your own home. Get the QP check for openings, the LEW for wiring, and verify every estimate in `bom.md` against live prices before spending. Design only; no purchases have been made.
