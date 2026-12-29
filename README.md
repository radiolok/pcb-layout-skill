# PCB Layout and Review

A Codex skill for planning, placing, routing, and reviewing printed circuit boards. It guides the agent through a board one functional block at a time, with explicit checks for return paths, power delivery, signal integrity, assembly, and fabrication.

The design workflow is EDA-independent. The repository includes KiCad 10 command examples and an optional Python tool for comparing routed boards.

## Install

Clone the repository and copy the [pcb-layout](skills/pcb-layout/) directory into your Codex skills directory. The commands below use the default location and stop if a skill with the same name already exists. If you set `CODEX_HOME`, use its `skills` subdirectory instead.

### Linux and macOS

```sh
git clone https://github.com/radiolok/pcb-layout-skill.git
mkdir -p "$HOME/.codex/skills"
dest="$HOME/.codex/skills/pcb-layout"
if [ -e "$dest" ]; then
  echo "Already installed at $dest"
else
  cp -R pcb-layout-skill/skills/pcb-layout "$dest"
fi
```

### Windows PowerShell

```powershell
git clone https://github.com/radiolok/pcb-layout-skill.git
$dest = Join-Path $HOME '.codex/skills/pcb-layout'
if (Test-Path -LiteralPath $dest) { throw "Already installed at $dest" }
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Copy-Item -Recurse -LiteralPath './pcb-layout-skill/skills/pcb-layout' -Destination $dest
```

Start a new Codex session in the board project and invoke `$pcb-layout`. For an update, pull changes in the clone and review differences before replacing your installed copy.

## Example requests

**Review an existing design**

> Use $pcb-layout to review the switching regulator and ADC sections. Keep the files unchanged. Identify the highest-risk current loops, show affected pins and layers, and explain how to verify each proposed fix.

**Route a block**

> Use $pcb-layout to place and route the USB interface. Preserve the mounting holes and connector position. Use the supplied stackup and PHY data sheet. Show the pair over its reference plane and list any unverified constraints.

**Compare two revisions**

> Use $pcb-layout to compare the previous and current boards. Report nets that gained vias or length, inspect the largest regressions, and explain which changes improve the return path.

## How the skill makes decisions

The agent collects constraints from the active project, device documentation, interface specifications, and fabrication process. It distinguishes hard limits from preferred values and scopes exceptions to the affected objects. Project-specific dimensions belong with the design.

The workflow prioritizes electrical requirements and manufacturability before reducing length and via count. Reports identify affected components, nets, and layers, explain tradeoffs, and separate verified results from open questions. Board edits require access to suitable CAD tools and design files.

| Resource | Purpose |
|---|---|
| [Skill instructions](skills/pcb-layout/SKILL.md) | Scope, placement sequence, routing decisions, and deliverables |
| [Engineering guide](skills/pcb-layout/references/layout.md) | Stackup, EMC, decoupling, power conversion, analog, clocks, interfaces, thermal design, and primary sources |
| [Review checklist](skills/pcb-layout/references/review.md) | Trace geometry, pours, DFM, KiCad checks, and measurement conventions |
| [Routing measurements](skills/pcb-layout/scripts/measure.py) | Read-only per-net length and via reports for KiCad |
| [Codex metadata](skills/pcb-layout/agents/openai.yaml) | Display name, description, and example prompt |

## Optional KiCad comparison tool

Run from the repository root with a Python interpreter that can import KiCad's `pcbnew` module. The general skill and reference documents have no Python dependency.

```sh
python skills/pcb-layout/scripts/measure.py current.kicad_pcb --out current.csv
python skills/pcb-layout/scripts/measure.py current.kicad_pcb --before previous.kicad_pcb --out comparison.csv
```

The script creates a new UTF-8 CSV using a semicolon delimiter and refuses to overwrite an existing file. Positive deltas indicate more copper length or more vias in the current revision. Nets are matched by full name. An added or removed net is compared with zero. Review renamed nets manually.

The report measures routed centerline length. It excludes copper pours, pads, vertical via barrels, and package delays. Use the [verification checklist](skills/pcb-layout/references/review.md) to assess electrical performance and manufacturing readiness.

## Sources and scope

The guide links to application notes from Texas Instruments, Analog Devices, STMicroelectronics, and NXP, fabrication guidance from Eurocircuits, and KiCad documentation. Confirm device-specific values and fabrication capabilities before release. A clean DRC report alone cannot verify impedance, EMC, or thermal margins.

## Test the measurement tool

Run `python tests/check_measure.py` with KiCad Python. The test creates two temporary boards and checks per-net measurements, signed deltas, single-board mode, overwrite protection, and input file integrity.

## License

The skill, scripts, and tests are licensed under the [BSD-3-Clause license](LICENSE). Third-party documents linked from the guide retain their own terms.
