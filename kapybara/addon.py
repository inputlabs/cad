# /// script
# requires-python = ">=3.11"
# ///

from pathlib import Path
import zipfile

REPO_DIR = Path(__file__).resolve().parents[1]
ADDON_DIR = REPO_DIR / 'lib' / 'scene_as_json'
OUTPUT_PATH = REPO_DIR / 'release' / 'scene_as_json_(blender_addon).zip'


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUTPUT_PATH, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        zf.write(ADDON_DIR / 'blender_manifest.toml', arcname='blender_manifest.toml')
        for path in sorted(ADDON_DIR.glob('*.py')):
            zf.write(path, arcname=path.name)
    print(f'Exported {OUTPUT_PATH}')


if __name__ == '__main__':
    main()
