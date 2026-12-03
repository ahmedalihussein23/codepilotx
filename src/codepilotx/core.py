from __future__ import annotations
import shlex,subprocess
from pathlib import Path, PurePosixPath

def _safe_path(raw:str)->bool:
 if raw=="/dev/null":return True
 path=raw[2:] if raw.startswith(('a/','b/')) else raw
 p=PurePosixPath(path)
 return not p.is_absolute() and all(x not in {'..',''} for x in p.parts) and '\\' not in path and '\x00' not in path

def validate_paths(patch:str)->list[str]:
 paths=[]
 for line in patch.splitlines():
  if line.startswith('diff --git '):
   try: pair=shlex.split(line[len('diff --git '):])
   except ValueError as exc:raise ValueError('unsupported diff path quoting') from exc
   if len(pair)!=2 or not all(_safe_path(x) for x in pair):raise ValueError('patch contains an unsafe or unsupported path')
   paths.extend(pair)
  elif line.startswith(('--- ','+++ ')):
   path=line[4:].split('\t',1)[0].split(' ',1)[0]
   if not _safe_path(path):raise ValueError('patch contains an unsafe path')
  elif line.startswith('GIT binary patch') or line.startswith('Binary files '):
   raise ValueError('binary patches are not supported')
 return sorted(set(paths))

def check_patch(root:str|Path,patch:str)->dict:
 base=Path(root).resolve()
 if not (base/'.git').exists():raise ValueError('target must be a Git working tree')
 paths=validate_paths(patch)
 proc=subprocess.run(['git','apply','--check','-'],cwd=base,input=patch,text=True,capture_output=True,check=False)
 return {'applicable':proc.returncode==0,'paths':paths,'diagnostic':proc.stderr.strip() if proc.returncode else 'git apply --check passed'}

def apply_patch(root:str|Path,patch:str)->dict:
 result=check_patch(root,patch)
 if not result['applicable']:raise ValueError(result['diagnostic'])
 proc=subprocess.run(['git','apply','-'],cwd=Path(root).resolve(),input=patch,text=True,capture_output=True,check=False)
 if proc.returncode:raise RuntimeError(proc.stderr.strip() or 'git apply failed')
 return result
