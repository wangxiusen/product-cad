"""Build offline release archives from an explicit list of public skill files."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'product-cad'
DIST = ROOT / 'dist'
FILES = (
    'SKILL.md', 'agents/openai.yaml',
    'references/concept.md', 'references/multiview.md', 'references/blender.md',
    'references/build-and-check.md', 'references/project.md',
    'references/prompts.md', 'references/production.md',
    'assets/review.md', 'assets/project.json', 'scripts/check_project.py',
    'assets/handle/design.json', 'assets/handle/handle_profile.py',
    'assets/handle/make_blender.py', 'assets/handle/make_cad.py', 'scripts/check_step.py',
)


def package(name, prefix, plugin=False):
    source = {prefix + f: SKILL / f for f in FILES}
    if plugin:
        source['plugin.json'] = ROOT / 'plugin.json'
    if (ROOT / "LICENSE").is_file():
        source['LICENSE' if plugin else prefix + 'LICENSE'] = ROOT / 'LICENSE'
    target = DIST / name
    with ZipFile(target, 'w') as z:
        for path, file in sorted(source.items()):
            if file.is_symlink() or ROOT not in file.resolve().parents:
                raise ValueError(path)
            info = ZipInfo(path)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, file.read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(target) as z:
        if z.testzip() or any(z.read(p) != f.read_bytes() for p, f in source.items()):
            raise ValueError(name)
    return f"{sha256(target.read_bytes()).hexdigest()}  {name}\n"


if __name__ == '__main__':
    DIST.mkdir(exist_ok=True)
    checks = [
        package('product-cad.zip', 'product-cad/'),
        package('product-cad-skill.zip', ''),
        package('product-cad-chatgpt.zip', 'skills/product-cad/', plugin=True),
    ]
    (DIST / 'SHA256SUMS.txt').write_bytes(''.join(checks).encode('ascii'))
    print(''.join(checks), end='')
