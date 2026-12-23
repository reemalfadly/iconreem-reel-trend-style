"""Build the one-folder skill ZIP that people drag into Claude.

    python scripts/build_zip.py        ->  dist/iconreem-reel-trend-style.zip
"""
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = 'iconreem-reel-trend-style'
OUT = ROOT / 'dist' / f'{NAME}.zip'

INSTALL = f"""# تثبيت مهارة {NAME}

إلى Claude: صاحب هذا الملف يريد تثبيت المهارة.

1. انسخ هذا المجلد كاملًا إلى مجلد المهارات الشخصي `~/.claude/skills/{NAME}/`
   (في ويندوز: `%USERPROFILE%\\.claude\\skills\\{NAME}\\`). إن كان موجودًا فاستأذن قبل استبداله.
2. افحص المتطلبات: Node 18 فأحدث، وffmpeg، وPython 3 مع numpy. سمِّ الناقص واستأذن قبل تثبيته.
3. قل إن المهارة ثُبّتت، ثم اعرض قائمة الستايلات من `SKILL.md` كما هي، وانتظر الفكرة ورقم الستايل.
"""


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def main():
    styles = sorted(p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md') if p.parent.name != 'reel')

    entry = read('skills/reel/SKILL.md').replace('name: reel', f'name: {NAME}', 1)
    entry = re.sub(r'\.\./([a-z0-9-]+)/SKILL\.md', r'styles/\1.md', entry)
    entry = entry.replace('../../references/common.md', 'common.md').replace('../../tools/', 'tools/')

    common = read('references/common.md').replace('../../tools/', 'tools/').replace('<مجلد الإضافة>', '<مجلد المهارة>')

    files = {'SKILL.md': entry, 'common.md': common, 'INSTALL.md': INSTALL, 'LICENSE': read('LICENSE')}
    for style in styles:
        body = re.sub(r'\A---\n.*?\n---\n', '', read(f'skills/{style}/SKILL.md'), flags=re.S)
        files[f'styles/{style}.md'] = body.replace('../../references/common.md', '../common.md').replace('../../tools/', '../tools/')
    for tool in ('render.mjs', 'sfx.py', 'template.html'):
        files[f'tools/{tool}'] = read(f'tools/{tool}')

    OUT.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, data in sorted(files.items()):
            z.writestr(f'{NAME}/{name}', data)
    print(f'{OUT}  ({len(files)} files, {OUT.stat().st_size} bytes)')


if __name__ == '__main__':
    main()
