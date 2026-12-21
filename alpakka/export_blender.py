# /// script
# requires-python = "==3.11.*"
# dependencies = [
#     "bpy==4.5.3",
# ]
# ///

import bpy
import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parents[1]
BLEND_DIR = REPO_DIR / 'alpakka' / 'blender'
STL_DIR = REPO_DIR / 'release' / 'alpakka' / 'stl'
VARIANTS_DIR = STL_DIR / 'variants'

class Entry:
    def __init__(
            self,
            blend_file,
            stl_name,
            axis_up='Z',
            axis_forward='Y',
            merge=False,
            split=False,
            rotate=False,
            tolerance=False,
            mirror=False,
        ):
        self.blend_file = blend_file
        self.stl_name_base = stl_name
        self.stl_name = stl_name
        self.axis_up = axis_up
        self.axis_forward = axis_forward
        self.merge = merge  # Export all objects in the scene merged.
        self.split = split
        self.rotate = rotate
        self.tolerance = tolerance
        self.mirror = mirror

    @property
    def objects(self):
        return [o for o in bpy.context.scene.objects if o.type == 'MESH']

    def output_paths(self):
        if self.tolerance:
            return [
                STL_DIR / f'{self.stl_name_base}.stl',
                VARIANTS_DIR / f'{self.stl_name_base}_tight.stl',
            ]
        paths = [STL_DIR / f'{self.stl_name_base}.stl']
        if self.mirror:
            paths.append(STL_DIR / f"{self.stl_name_base.replace('R', 'L')}.stl")
        return paths

    def clean(self):
        for path in self.output_paths():
            path.unlink(missing_ok=True)

    def run(self):
        self.clean()
        bpy.ops.wm.open_mainfile(filepath=str(BLEND_DIR / self.blend_file))
        self.process()

    def process(self, variant=False, output_dir=STL_DIR):
        bpy.ops.object.select_all(action='DESELECT')
        if not variant and self.tolerance:
            self.process_tight()
            self.process_loose()
            return
        for ob in self.objects:
            if not ob.visible_get():
                continue
            bpy.context.view_layer.objects.active = ob
            ob.select_set(True)
            if self.rotate:
                self.do_rotate(ob)
            if self.split:
                self.do_split(ob)
            if not self.merge:
                self.export(output_dir)
                ob.select_set(False)
        if self.merge:
            self.export(output_dir)
        if not variant and self.mirror:
            self.process_mirror()

    def do_rotate(self, ob):
        for mod in ob.modifiers:
            if 'rotation' in mod.name:
                mod.show_viewport = True

    def do_split(self, ob):
        for mod in ob.modifiers:
            if 'instance' in mod.name:
                mod.show_viewport = False

    def process_tight(self):
        for ob in self.objects:
            for mod in ob.modifiers:
                if 'loose' in mod.name:
                    mod.show_viewport = False
                if 'tight' in mod.name:
                    mod.show_viewport = True
        self.stl_name = f'{self.stl_name_base}_tight'
        self.process(variant=True, output_dir=VARIANTS_DIR)

    def process_loose(self):
        for ob in self.objects:
            for mod in ob.modifiers:
                if 'loose' in mod.name:
                    mod.show_viewport = True
                if 'tight' in mod.name:
                    mod.show_viewport = False
        self.stl_name = self.stl_name_base
        self.process(variant=True, output_dir=STL_DIR)

    def process_mirror(self):
        for ob in self.objects:
            for mod in ob.modifiers:
                if 'Mirror print' in mod.name:
                    mod.show_viewport = True
        self.stl_name = self.stl_name_base.replace('R', 'L')
        self.process(variant=True)

    def export(self, output_dir=STL_DIR):
        path = output_dir / f'{self.stl_name}.stl'
        print(f'Exporting {path.relative_to(STL_DIR)}')
        bpy.ops.wm.stl_export(
            filepath=str(path),
            export_selected_objects=True,
            up_axis=self.axis_up,
            forward_axis=self.axis_forward,
        )


ENTRIES = [
    Entry('case_front.blend',      '015mm_front'),
    Entry('case_back.blend',       '015mm_back', 'NEGATIVE_Z'),
    Entry('trigger_R2.blend',      '015mm_trigger_R2', 'NEGATIVE_Z', split=True, mirror=True),
    Entry('trigger_R4.blend',      '015mm_trigger_R4', 'NEGATIVE_Y', 'NEGATIVE_Z', split=True, mirror=True),
    Entry('anchor.blend',          '015mm_anchors_2x', 'NEGATIVE_Z', split=True),
    Entry('thumbstick.blend',      '007mm_thumbstick_L', tolerance=True),
    Entry('button_home.blend',     '007mm_home', rotate=True),
    Entry('soldering_stand.blend', '020mm_solderstand', 'NEGATIVE_Z', merge=True),
]


def main():
    STL_DIR.mkdir(parents=True, exist_ok=True)
    VARIANTS_DIR.mkdir(parents=True, exist_ok=True)
    if len(sys.argv) > 1:
        targets = {Path(arg).name for arg in sys.argv[1:]}
        selected = [e for e in ENTRIES if e.blend_file in targets]
    else:
        selected = ENTRIES
    for entry in selected:
        entry.run()


if __name__ == '__main__':
    main()
