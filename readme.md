# Input Labs CAD models

*3D-printed models for Alpakka and Kapybara controllers reference designs.*

## Project links
- [Firmware](https://github.com/inputlabs/alpakka_firmware).
- [PCB](https://github.com/inputlabs/alpakka_pcb).
- [CAD](https://github.com/inputlabs/alpakka_case). _(You are here)_

## Additional links
- [Input Labs website](https://www.inputlasb.io).
- [Alpakka Manual](https://inputlabs.io/devices/alpakka/manual).

## Alpakka controller

### Previews
<span><img width='250px' src='./preview/print_A.png'/></span>
<span><img width='250px' src='./preview/print_B.png'/></span>
<span><img width='250px' src='./preview/print_C.png'/></span>
<span><img width='250px' src='./preview/print_D.png'/></span>
<span><img width='250px' src='./preview/print_E.png'/></span>
<span><img width='250px' src='./preview/print_F.png'/></span>
<br>*(Previews might be outdated)*

### Dependencies
- [Astral UV](https://docs.astral.sh/uv/) Python dependency manager and environment runner.

## Alpakka CAD dependencies
- Git LFS. _(See below)_
- Blender >= `4.5.0` _(Only required for editing)_
- Build123d == `0.9.1` _(Only required for editing)_
- OCP CAD viewer (VSCode Build123d editor). _(optional)_

## Kapybara CAD dependencies
- Blender == `5.2.0 LTS` _(Only required for editing)_
- Blender `Scene as JSON` addon _(See below)_

## LFS and file download
If you only want to download the Blender and STL files **DO NOT USE download ZIP** GitHub button, since it is not compatible with LFS (Large File Storage), but instead get the files from the [latest release](https://github.com/inputlabs/alpakka_case/releases/latest) package.

To use Git with Alpakka Blender files it is required to install Git [Large File Storage](https://git-lfs.github.com).

## Exported filename labels
- `015mm`: 0.15mm layer height, default for most prints.
- `007mm`: 0.07mm layer height, for parts that require extra finesse.
- `020mm`: 0.20mm layer height, for tools that we want to print fast.
- `2x`, `4x`: To be printed multiple times.
- `CONDUCTIVE`: Electrically conductive filament.

It is very recommended to follow these indications, and to check the [Manual](https://inputlabs.io/devices/alpakka/manual/diy_case) for more details.

## Migration to Build123d
We are in the process of migrating 3D modelling from Blender to [Build123D](https://build123d.readthedocs.io), we decided to make the migration gradually, one part at a time.

The original Blender parts are still located in `blender/` folder.

While parts that are already ported into Build123D are located in `build123d/` folder.

The export script will create `STL` for all Blender and Build123D parts, and `STEP` only for Build123d parts.

### Developer commands
**Alpakka**
- `uv run alpakka/export.py` - Generate all Alpakka parts.
- `uv run alpakka/export_blender.py` - Generate Alpakka parts designed on Blender.
- `uv run alpakka/export_b123d.py` - Generate Alpakka parts designed on Build123d.

**Kapybara**
- `uv run kapybara/export.py` - Generate all Kapybara parts.
- `uv run kapybara/addon.py` - Generate Blender addon. _(for drag&drop install)_
