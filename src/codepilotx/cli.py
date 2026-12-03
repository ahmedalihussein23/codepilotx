import argparse,sys
from pathlib import Path
from .core import check_patch,apply_patch,validate_paths
def main():
 p=argparse.ArgumentParser(prog="codepilotx",description="Preflight a unified diff; modifying files requires explicit --apply.");p.add_argument("repository");p.add_argument("patch_file");p.add_argument("--apply",action="store_true");a=p.parse_args()
 try:
  patch=Path(a.patch_file).read_text(encoding="utf-8");r=apply_patch(a.repository,patch) if a.apply else check_patch(a.repository,patch);print(r);raise SystemExit(0 if r["applicable"] else 1)
 except (OSError,ValueError,RuntimeError) as e:print(f"codepilotx: {e}",file=sys.stderr);raise SystemExit(2)
if __name__=="__main__":main()
