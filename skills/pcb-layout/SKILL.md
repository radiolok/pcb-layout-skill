---
name: pcb-layout
description: Design, place, route, and review printed circuit boards, especially KiCad projects. Use for PCB stackup decisions, component placement, analog and digital routing, power distribution, return paths, EMC, thermal reliefs, DFM, and board revision comparisons.
---

# PCB layout and review

Match the scope of the request. For a review, lead with findings tied to specific pins, layers, and coordinates. For layout work, save a baseline, edit the project, and verify the result. Preserve reference designators, pin assignments, fixed mechanical features, and schematic connectivity unless the task calls for changing them.

## Before placement

1. Check the schematic, BOM, package, and pinout against the exact orderable part. Confirm the drawing orientation, pin 1, exposed pad, hidden supply pins, NC/DNC pins, voltage domains, sequencing, reset, boot, programming access, and test points. Check logic levels and behavior when one domain is unpowered.
2. Build a constraint table for affected nets. Record the source and section, applicable conditions, mandatory limit, preferred value, and verification method. Separate interface and safety requirements, device specifications, fabrication capabilities, recommendations, and user preferences. Resolve conflicts explicitly. Recalculate evaluation-board geometry when the stackup changes.
3. Establish the outline, mounting pattern, cable entry, mating envelopes, height limits, tool access, and restrictions on both sides. Ask for missing information only when it blocks a decision. A preliminary placement can proceed with an unknown stackup. Leave controlled impedance open until the stack is known.
4. Identify each signal layer's nearest reference and the path back to the source. Mark switching loops, noise sources, sensitive circuits, cable interfaces, and heat sources. Consult the relevant sections of the [engineering guide](references/layout.md). Check numerical limits against current documentation for the exact device and operating mode.

## Place and route one block at a time

- Reserve space and routing corridors for all blocks. Start with fixed mechanics and port protection, then tackle the tightest constraints. Check escape routes for dense packages, buses, and power before filling the remaining space.
- Place the main device and supporting parts in current-flow order. Try rotation, relocation, or exchanging the physical positions of equivalent parts while preserving connectivity. Route critical loops, returns, and local connections immediately. Check interactions with adjacent blocks before moving on.
- If the last connection needs a long detour, revisit the placement. Rank alternatives by mandatory constraints, electrical behavior and return paths, manufacturability, then trace length, layer changes, and readability. Align parts where it helps assembly or mechanics without compromising routing.
- Apply the [geometry and verification checklist](references/review.md) when editing copper or preparing deliverables. Read project-specific rules from the active workspace. Keep exceptions scoped to the board, revision, and objects that require them.

## Verify and report

Refill zones after changes. Check schematic parity and DRC. Inspect each layer and overlay critical routes on their reference planes. For KiCad revision comparisons, follow the [measurement instructions](references/review.md#compare-revisions) and use [measure.py](scripts/measure.py). Investigate individual regressions even when total length decreases.

Report what changed, how it was verified, which exceptions remain, and which claims require calculation, fabrication data, or measurement. Include current artifacts and close-ups of edited areas. Distinguish measured geometry from assumptions about electrical performance.
