"""Keep three successful portfolio releases after Pages has deployed successfully."""
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / '.publish/release-manifest.json').read_text(encoding='utf-8'))
repo = 'noahchien/portfolio'
tag = manifest['releaseTag']
def gh(*args):
    return subprocess.check_output(['gh', *args], cwd=ROOT, text=True)
existing = subprocess.run(['gh', 'release', 'view', tag, '--repo', repo],
                          cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
assets = [str(ROOT / '.publish' / n) for n in
          ('portfolio-site.zip', 'portfolio-site.zip.sha256', 'release-manifest.json')]
if existing.returncode:
    subprocess.run(['gh', 'release', 'create', tag, '--repo', repo, '--target',
                    manifest['sourceSha'], '--title', 'Portfolio ' + manifest['sourceSha'][:12],
                    '--notes', 'Successful GitHub Pages publication. Same immutable package for Mac backup.',
                    '--latest=false', *assets], cwd=ROOT, check=True)
else:
    # Retry must never silently replace immutable release assets.
    actual = gh('api', 'repos/' + repo + '/releases/tags/' + tag)
    data = json.loads(actual)
    if {a['name'] for a in data['assets']} != {Path(a).name for a in assets}:
        raise SystemExit('Existing release incomplete: inspect rather than overwrite')
    recorded = json.loads(gh('release', 'download', tag, '--repo', repo,
                             '--pattern', 'release-manifest.json', '--output', '-'))
    if recorded != manifest:
        raise SystemExit('Existing immutable release differs: refusing replacement')
releases = json.loads(gh('api', 'repos/' + repo + '/releases?per_page=100'))
eligible = [r for r in releases if r['tag_name'].startswith('portfolio-')
            and not r['draft'] and not r['prerelease']]
eligible.sort(key=lambda r: (r['published_at'], r['id']), reverse=True)
for release in eligible[3:]:
    # Delete old publication assets only. Source commits and tags remain.
    subprocess.run(['gh', 'release', 'delete', release['tag_name'], '--repo', repo, '--yes'],
                   cwd=ROOT, check=True)
print('Publication package recorded; latest three successful release packages retained.')
