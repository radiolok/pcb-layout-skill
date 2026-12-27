# PCB engineering guide

Select the sections relevant to the circuit. Each section links to source material with diagrams or worked examples. Before adopting a value, confirm the device, package, mode, document revision, and stackup. Use the actual interface specification and the fabricator's process limits for sign-off.

## Stackup, EMC, and return paths

[NXP AN2321, ground return loops](https://www.nxp.com/docs/en/application-note/AN2321.pdf) · [TI SPRAAR7J, sections 2–3](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf)

- Check driver edge rates even on infrequently toggled GPIOs. Compare propagation delay with rise and fall times. When flight time is significant relative to an edge, evaluate reflections, topology, and termination including the package, load, connector, and cable. Check each stub on a multidrop bus.
- Sketch the complete current loop from source to receiver and back, including supply pins and local capacitors. At high frequencies, return current tends to follow the trace on nearby reference copper. Inspect plane splits, pour edges, rows of antipads, and narrow bridges. Establish a close, continuous reference before adding via fences.
- When switching between two ground references on the same net, place a return via near the signal via. For a change between ground and a supply reference, first seek a route that retains the original reference. If the change is unavoidable, verify the high-frequency return through nearby decoupling. Preserve isolation barriers and keep distinct domains electrically separate as specified.
- On two layers, reserve continuous return copper and look for slots created by cross-routing. On a four-layer signal/GND/power/signal stack, inspect bottom routes over supply boundaries. Move critical lines over ground or revise the plane allocation. Reconsider the stack if the conflict recurs.
- Shorten parallel runs between aggressors and victims. Choose spacing relative to reference-plane distance. Check broadside coupling between adjacent signal layers. For ribbon cables, trace the return through specific connector pins and conductors.

## Power distribution and decoupling

[Analog Devices MT-101, Decoupling Techniques](https://www.analog.com/media/en/training-seminars/tutorials/MT-101.pdf) · [ST AN4488, supplies and section 8](https://www.st.com/content/ccc/resource/technical/document/application_note/76/f9/c8/10/8a/33/4b/f0/DM00115714.pdf/files/DM00115714.pdf/jcr%3Acontent/translations/en.DM00115714.pdf)

- Sketch each capacitor → supply pin → die → return pin → capacitor loop. Compare loop area and shared inductance. A capacitor close to the package with a long ground route can perform worse than one with a closely spaced pair of vias. Minimize narrow paths shared by multiple capacitors.
- Estimate local and bulk capacitance from allowed droop, load step, and source response time. The first-order estimate C ≥ ΔI × Δt / ΔV covers charge depletion alone. Include ESR, ESL, DC bias in ceramic capacitors, temperature, and regulator stability. For complex power distribution networks, evaluate the target impedance ΔV / ΔI over the relevant frequency band and check resonances.
- Check every supply branch and its return. Estimate resistance with R = ρL / (wt) using actual copper thickness, then check voltage drop, I²R loss, necks, bridges, spokes, vias, and contacts. Assess temperature rise using fabrication data or a thermal model. Drill diameter alone cannot establish via ampacity.
- For MCUs, identify every digital, analog, reference, backup, and internal regulator pin in the selected package. Follow the specified regulator mode and external capacitor requirements. Verify each capacitor's return to the intended pin. Keep internal regulator capacitor pins dedicated to their documented purpose.

## Switching regulators and current sensing

[Analog Devices AN-136, current-loop diagrams and layout checklist](https://www.analog.com/en/resources/app-notes/an-136.html)

1. Draw current flow in both switching states and identify the difference. For a synchronous buck converter, focus on the input ceramic capacitor and both switches. For a boost converter, inspect the output capacitor, switch, and rectifier. Check both modes of a buck-boost converter.
2. Close the high di/dt loop first using short, wide connections. Keep the driver, gate, and source return close together. Limit switch-node copper to what current and thermal requirements justify. Keep feedback, current sensing, clocks, and connectors away. Check the inductor vendor's guidance on underlying copper.
3. Sense the regulated voltage at the specified point after the filter. Place the divider near the feedback pin. Run a separate Kelvin pair from the shunt sense contacts to exclude voltage drop in power copper. Follow the controller's recommended analog and power ground connection.

## Analog and mixed-signal circuits

[Analog Devices, mixed-signal PCB layout](https://www.analog.com/en/resources/analog-dialogue/articles/what-are-the-basic-guidelines-for-layout-design-of-mixed-signal-pcbs.html) · [Analog Devices, high-speed PCB layout](https://www.analog.com/en/resources/analog-dialogue/articles/high-speed-printed-circuit-board-layout.html)

- Place an ADC at the boundary between functional areas. Face analog inputs toward the source and digital outputs toward the controller. Keep clock and power returns away from the voltage reference and input filter. Check that the input settles within the acquisition time.
- For a shared, non-isolated system, start with continuous ground. Pin names such as AGND and DGND alone do not justify cutting the plane. If separate returns are required, show their connection point and verify that no signals cross the gap.
- Keep a high-speed amplifier's feedback resistor close to its inverting input. If summing-node capacitance affects stability, evaluate a local copper cutout and check neighboring returns. For leakage-sensitive inputs, consider surface cleanliness and a low-impedance guard driven near the input potential.

## Crystals and clocks

[ST AN2867, layout recommendations and failure examples](https://www.st.com/resource/en/application_note/cd00221665-oscillator-design-guide-for-stm8af-al-s-stm32-mcus-and-mpus-stmicroelectronics.pdf)

Place the resonator and load capacitors near the oscillator pins. Minimize loop area and keep unrelated routes out of the oscillator region on adjacent layers. Avoid vias where practical. Follow the device family's layout drawing for local reference copper and guard rings.

For a crystal with two load capacitors, estimate CL ≈ C1 × C2 / (C1 + C2) + Cstray. Include trace, input, and guard capacitance. Check startup margin, ESR, drive level, and startup at voltage and temperature extremes. A probe on the oscillator input can disturb oscillation.

## USB, differential pairs, and port protection

[ST AN4879, FS, HS and ULPI](https://www.st.com/resource/en/application_note/an4879-usb-hardware-and-pcb-guidelines-stmicroelectronics.pdf) · [TI SLVA680A, section 3](https://www.ti.com/lit/an/slva680a/slva680a.pdf) · [TI SPRAAR7J](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf)

- Identify the actual PHY, role, speed, VBUS arrangement, pull-ups, and series termination requirements. Distinguish the D+/D− pair from a parallel ULPI bus. Check whether the PHY already integrates termination before adding resistors.
- Place TVS protection at the connector. Route through the protection pads to the circuit, avoiding long branches. Give discharge current a short, wide path consistent with the chosen protection scheme. Separate exposed and protected sections. Check TVS capacitance and the shield current path.
- Derive pair width and spacing from target impedance, dielectric thickness, Dk, copper profile, mask, and nearby pours. Confirm geometry with the fabricator. Maintain reference continuity, symmetry, spacing, and equivalent transitions. Minimize uncoupled sections, test stubs, and unused via barrels.
- Check end-to-end delay across all net segments on both sides of series components. Correct local asymmetry near its origin when the skew budget warrants it. Evaluate coupling between adjacent legs of a meander. For synchronous buses, compare delays against setup and hold budgets.

## Thermal design and fabrication

[TI SLMA004B, PowerPAD](https://www.ti.com/lit/ab/slma004b/slma004b.pdf) · [Eurocircuits, solder mask over vias and pads](https://www.eurocircuits.com/technical-guidelines/pcb-manufacturing-technology/soldermask-for-via-holes-and-pads/)

Verify the exposed pad's net, heat-spreading copper, thermal via array, and paste apertures against the package drawing. Agree on via-in-pad filling and capping with the fabricator and assembler. Tenting does not guarantee a filled hole. Estimate worst-case dissipation and the thermal path to air or chassis. Datasheet θJA depends on the test board. Check exposed-pad thermal requirements before adding thermal reliefs.
