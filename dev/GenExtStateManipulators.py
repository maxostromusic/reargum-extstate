# GenExtStateManipulators.py
import string
from pathlib import Path

from SendArgs import EXTSTATE_MANIPULATORS_DIR, INVALID_PATH_CHARS, CHAR_LUA_PATH_FMT

TEMPLATE_STR: str = 'ExtStateManipulatorTemplate'

SCRIPT_DIR: Path = Path(__file__).parent
EXTSTATE_MANIPULATOR_TEMPLATE: Path = SCRIPT_DIR / f'{TEMPLATE_STR}.lua'

with EXTSTATE_MANIPULATOR_TEMPLATE.open('r', encoding='utf-8') as f:
    extstate_manipulator_template_content = f.read()

keys = [
    *string.ascii_lowercase,
    *string.ascii_uppercase,
    *string.digits,
    '-', '=', '[', ';', "'", ',', '.', ' ',
    *INVALID_PATH_CHARS.keys()
]

for key in keys:
    file_char = '^'+key if key.isupper() else INVALID_PATH_CHARS.get(key, key)
    dest_file = EXTSTATE_MANIPULATORS_DIR / CHAR_LUA_PATH_FMT.format(char=file_char)
    content = extstate_manipulator_template_content.replace(TEMPLATE_STR, key)
    with dest_file.open('w', encoding='utf-8') as f:
        f.write(content)

print(EXTSTATE_MANIPULATORS_DIR)
