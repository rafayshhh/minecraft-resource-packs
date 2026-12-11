"""Generate original Phase 2 swords, resources, and wool textures."""
import argparse,sys
from Tools.combat_assets import AssetSourceError,generate,validate_manifest
def main():
 parser=argparse.ArgumentParser(); parser.add_argument("--check",action="store_true",help="verify outputs match sources without modifying them"); args=parser.parse_args()
 try:
  outputs=generate(check=args.check); validate_manifest()
 except AssetSourceError as exc:
  print(f"ERROR: {exc}",file=sys.stderr); return 1
 print(("Verified" if args.check else "Generated")+f" {len(outputs)} combat assets")
 for path in outputs: print(f"  {path}")
 return 0
if __name__=="__main__": sys.exit(main())
