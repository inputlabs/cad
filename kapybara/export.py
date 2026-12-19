# /// script
# requires-python = "==3.13.*"
# dependencies = [
#     "bpy==5.2.6",
#     "scene-as-json",
# ]
#
# [tool.uv.sources]
# scene-as-json = { path = "../lib", editable = true }
# ///

# Built-in modules.
from pathlib import Path
import shutil
# Installed modules.
import bpy
import scene_as_json

REPO_DIR = Path(__file__).resolve().parents[1]

def select_object(obj):
    bpy.ops.object.select_all(action='DESELECT')
    obj.hide_set(False)
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj

def export_stl(obj, output_dir):
    select_object(obj)
    output_path = output_dir / f'{obj.name}.stl'
    bpy.ops.wm.stl_export(
        filepath=str(output_path),
        export_selected_objects=True,
        apply_modifiers=True,
    )
    print(f'Exported {output_path}')
    return output_path

def main():
    # Enable Blender addon.
    scene_as_json.register()
    # Load the scene via the File -> Import -> Scene from JSON folder operator.
    # Trailing slash is required to match UI behavior.
    scene_dir = REPO_DIR / 'kapybara' / 'blender'
    bpy.ops.scene_as_json.import_scene(directory=f'{scene_dir}/')
    # Clean up and recreate /release/kapybara before exporting.
    output_dir = REPO_DIR / 'release' / 'kapybara'
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    # Find and export all mesh objects with render enabled.
    renderable_objects = [
        obj for obj in bpy.data.objects
        if obj.type == 'MESH' and not obj.hide_render
    ]
    for obj in renderable_objects:
        export_stl(obj, output_dir)

if __name__ == '__main__':
    main()
