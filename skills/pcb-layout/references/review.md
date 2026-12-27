# Routing geometry and verification

## Trace geometry

- Leave an SMD pad perpendicular to the selected edge in the footprint's local coordinates. Prefer a straight exit along the lead axis extending beyond the copper before a 45° turn or smooth arc. Transform coordinates for rotated footprints. Inspect where both the centerline and the edges of the trace cross the actual pad contour. A tiny straight segment inside the pad can still produce a diagonal exit. Evaluate exceptions for dense fanout, RF structures, and special land patterns.
- For a centered trace between equal circular pads, the available width is pitch minus pad diameter minus twice the required clearance. For oval or staggered pads, inspect the narrowest passage along the entire route. Check drill spacing and mask webs separately.
- Select a consistent width between pins, branches, or layer changes. Try shifting a neighboring trace, rotating a component, or using another gap before narrowing. Where a bottleneck remains, compare a uniform permitted width with one local neck-down based on current, impedance, and length. Remove repeated short width changes. Recalculate controlled-impedance geometry when changing layers.
- Look for loops, needless layer changes, dead ends, short jogs, acute internal corners, and redundant vias. For two points on an unobstructed 45° grid, the reference length is max(dx, dy) + (√2 − 1) × min(dx, dy), where dx and dy are absolute offsets. Investigate large deviations. For branched nets, compare total copper length and individual driver-to-load paths separately.

## Pours and assembly

Select solid connections or thermal reliefs based on heat flow, current, inductance, and soldering method. Consider symmetric spokes for ordinary connector pins on large pours. Connect conventional stitching vias solidly. Check footprint and pad overrides. After filling, inspect the actual spoke count and widths, narrow necks, islands, competing pours, and traces that bypass reliefs. Check thermal balance at both ends of small passives.

Confirm copper and drill limits, annular rings including tolerances, drill-to-copper and copper-to-edge spacing, milled slots, mask webs, paste, plated and non-plated holes, and solder access. Establish whether the fabricator specifies drill or finished-hole diameters. Check the 3D assembly with mating parts and actual cable space.

For hazardous voltages, establish the applicable standard, working and impulse voltages, insulation type, pollution degree, altitude, and material group. Evaluate clearance through air and creepage along surfaces separately, including around mounting hardware. Ordinary signal spacing cannot establish insulation compliance.

## Verification workflow

1. Preserve an unmodified baseline. Record the tool version, project settings, custom rules, and pre-existing violations.
2. Distinguish router defaults from enforced limits. Check effective constraints on objects inside and just outside an exception. Avoid broad exclusions that hide unrelated faults.
3. Refill zones, check schematic parity, and inspect errors, warnings, exclusions, and unrouted connections. A successful command alone cannot certify a clean board.
4. Review the rendered copper and reference overlays. Check each sensitive path from source to load, its return, and all transitions. If a CAD tool is unavailable, state which checks remain open.
5. For a manufacturing release, generate fabrication plots and drill data from the verified revision. Open the exports in a viewer. Check registration, layer order, closed outlines, cutouts, and bottom-side orientation. Reconcile the BOM, DNP list, orientations, and assembly origins.

For every significant finding, give location, observation, physical cause, proposed change, and verification method. Separate confirmed violations, risks, and aesthetic preferences. DRC alone cannot establish EMC, impedance, or thermal performance.

## KiCad example

[PCB Editor 10, Board Setup, Custom Rules, Zones, DRC](https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html) · [KiCad CLI 10, pcb drc](https://docs.kicad.org/10.0/en/cli/cli.html)

Work with the matching project, custom rules, board, and schematic sheets. Check available flags with `kicad-cli pcb drc --help`. For KiCad 10 with a complete schematic, run the following in a working copy.

```sh
kicad-cli pcb drc --refill-zones --schematic-parity --format json -o drc.json board.kicad_pcb
```

Add `--save-board` only when editing is authorized and the filled zones should be saved. For a review, keep the original untouched. If the schematic is missing, omit `--schematic-parity` and disclose that parity was not checked.

## Compare revisions

For KiCad boards, use a Python interpreter with the matching `pcbnew` module. From the skill directory, run the [measurement script](../scripts/measure.py) with a new CSV filename.

```sh
python scripts/measure.py new.kicad_pcb --before old.kicad_pcb --out comparison.csv
```

Omit `--before` for one board. The script reads the board without saving it. Import net names as text in spreadsheet software. It sums straight segments and arcs by full net name, counts physical vias, and groups length by layer and width. Deltas are current minus baseline. Match renamed nets separately. The report excludes zones, via barrel length, pads, and propagation delay. Multiple widths on a net can belong to separate branches. Inspect the geometry before flagging a width change.

For other EDA tools, use native reports or an available read-only export to collect equivalent measurements. Record the measurement conventions and compare revisions using the same method.
