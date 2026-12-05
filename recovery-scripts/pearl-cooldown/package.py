from pathlib import Path
import zipfile
root=Path('work/pearl-cooldown')
with zipfile.ZipFile('outputs/BMSPearlCooldown-1.0.0.jar','w',zipfile.ZIP_DEFLATED) as z:
 for p in (root/'classes').rglob('*.class'):z.write(p,p.relative_to(root/'classes').as_posix())
 for name in ['plugin.yml','config.yml']:z.write(root/name,name)
print('Built configurable BMSPearlCooldown plugin')
