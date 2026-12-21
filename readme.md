# Input Labs CAD models

*3D-printed models for Alpakka and Kapybara controllers reference designs.*

<table>
  <thead>
    <tr>
      <th colspan="3">Alpakka / Kapybara repos</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="https://github.com/inputlabs/alpakka_firmware">Firmware</a></td>
      <td><a href="https://github.com/inputlabs/pcb">PCB</a></td>
      <td><a href="https://github.com/inputlabs/cad">CAD</a> <em>(You are here)</em></td>
    </tr>
  </tbody>
</table>

Additional links:
- [Input Labs website](https://www.inputlasb.io)
- [Alpakka Manual](https://inputlabs.io/devices/alpakka/manual)

## Previews
<span><img width='250px' src='./preview/print_A.png'/></span>
<span><img width='250px' src='./preview/print_B.png'/></span>
<span><img width='250px' src='./preview/print_C.png'/></span>
<span><img width='250px' src='./preview/print_D.png'/></span>
<span><img width='250px' src='./preview/print_E.png'/></span>
<span><img width='250px' src='./preview/print_F.png'/></span>
<br>*(Alpakka parts as illustration, Images might be outdated)*

## Dependencies
- [Astral UV](https://docs.astral.sh/uv/) Python dependency manager and env runner. <br>_(Follow install instructions in their website)_

**Alpakka**
- Git LFS. _(See below)_
- Blender >= `4.5.0` _(Only required for editing)_
- Build123d == `0.9.1` _(Only required for editing)_
- OCP CAD viewer (VSCode Build123d editor). _(optional)_

**Kapybara**
- Blender == `5.2.0 LTS` _(Only required for editing)_
- Blender `Scene as JSON` addon _(See below)_

## Developer commands
### Alpakka

| Command | Description |
| :--- | :--- |
| `uv run alpakka/export.py` | Generate all Alpakka parts |
| `uv run alpakka/export_blender.py` | Generate Alpakka parts designed on Blender |
| `uv run alpakka/export_b123d.py` | Generate Alpakka parts designed on Build123d |

### Kapybara

| Command | Description |
| :--- | :--- |
| `uv run kapybara/export.py` | Generate all Kapybara parts |
| `uv run kapybara/addon.py` | Zip Blender addon *(for drag&drop install)* |


## Alpakka CAD quirks
Some of the Alpakka parts are designed in Blender (`blender/*.blend` files) and some are designed in [Build123D](https://build123d.readthedocs.io) (`build123d/*.py` files).

All parts can be exported to `.stl` but only Build123d parts can be exported to `.step`.

If you only want to download the Blender and STL/STEP files get them from the [latest release](https://github.com/inputlabs/alpakka_case/releases/latest). **DO NOT USE** `Download ZIP` GitHub button, since it is not compatible with LFS (Large File Storage) and you will only get empty files.

To use Git with Alpakka `.blend` files it is required to install Git [Large File Storage](https://git-lfs.github.com).


## Kapybara CAD quirks
The Kapybara design is a Blender-only project that makes extensive use of modern Blender features to achieve parametric CAD, such as Geometry Nodes programming, Manifold boolean operators, and value drivers.

It uses `.json` files instead of `.blend` files to import/export Blender scenes, so collaboration and better tracking of changes with plain text (Git) is possible.

For this purpose we created a Blender add-on called "Scene as JSON", which is already prepared in [releases](https://github.com/inputlabs/alpakka_case/releases/latest) or generated via the command below.

- Install "Scene as JSON" `.zip` into Blender via drag&drop.
- To open the project, Blender menu: `File` -> `Import` -> `Scene from JSON folder`.
- To save the project, Blender menu: `File` -> `Export` -> `Scene to JSON folder`.
- (Blender JSON root folder is `kapybara/blender/`)


## Exported filename labels
| Prefix / Suffix | Description |
| :--- | :--- |
| `015mm_` | 0.15mm layer height, default for most prints. |
| `007mm_` | 0.07mm layer height, for parts that require extra finesse. |
| `020mm_` | 0.20mm layer height, for tools that we want to print fast. |
| `_2x`, `_4x` | Multiple identical copies to be printed. |
| `_CONDUCTIVE` | Electrically conductive filament. |

It is recommended to follow these indications, and to check the [Manual](https://inputlabs.io/devices/alpakka/manual/diy_case) for more details.
