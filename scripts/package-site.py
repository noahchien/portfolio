"""Create the same immutable static site package for Pages and Mac backup."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sha = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
if not re.fullmatch('[0-9a-f]{40}', sha):
    raise SystemExit('Expected full source commit SHA')
out = ROOT / '.publish'
out.mkdir(exist_ok=True)
site = out / 'site'
if site.exists():
    shutil.rmtree(site)  # Fixed generated path inside this checkout only.
site.mkdir()
allowed = {'.html', '.css', '.js', '.json', '.svg', '.png', '.jpg', '.jpeg',
           '.webp', '.gif', '.mp4', '.webm', '.ico', '.txt', '.woff', '.woff2'}
for source in sorted((ROOT / 'docs').rglob('*')):
    if source.is_symlink():
        raise SystemExit('Symlink in site source')
    if not source.is_file():
        continue
    rel = source.relative_to(ROOT / 'docs')
    if any(part.startswith('.') for part in rel.parts) or source.suffix.lower() not in allowed:
        raise SystemExit('Unexpected file in static site: ' + rel.as_posix())
    target = site / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
version = {'sourceRepository': 'noahchien/portfolio', 'sourceSha': sha,
           'releaseTag': 'portfolio-' + sha, 'formatVersion': 1}
(site / 'version.json').write_text(json.dumps(version, indent=2) + '\n', encoding='utf-8')
files = []
archive = out / 'portfolio-site.zip'
with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as package:
    for path in sorted(site.rglob('*')):
        if not path.is_file():
            continue
        data = path.read_bytes()
        name = path.relative_to(site).as_posix()
        files.append({'path': name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()})
        info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o100644 << 16
        package.writestr(info, data)
digest = hashlib.sha256(archive.read_bytes()).hexdigest()
(out / 'portfolio-site.zip.sha256').write_text(digest + '  portfolio-site.zip\n', encoding='ascii')
manifest = dict(version, archive='portfolio-site.zip', archiveSha256=digest,
                archiveBytes=archive.stat().st_size, fileCount=len(files), files=files)
(out / 'release-manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({k: v for k, v in manifest.items() if k != 'files'}))
