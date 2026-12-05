from panel import *
import yaml,time,shutil,zipfile,io
remote='/plugins/BlazeRoyale/battle-royale-loot.yml';before=read(remote);crystal=read('/plugins/BlazeRoyale/loot.yml')
loot=yaml.safe_load(before)
for name,amount,weight in [('tier-1','1',2),('tier-2','1',4),('tier-3','1-2',5),('airdrop','2-3',6)]:
 found=[e for e in loot[name]['entries'] if e['item']=='ENDER_PEARL'];assert len(found)==1
 found[0].update(amount=amount,weight=weight);print(name,'pearls',amount,'weight',weight)
assert any(e['item']=='custom:launch-pad' for e in loot['tier-2']['entries'])
pathlib.Path('work/pearl-cooldown/loot-before-pearl-reduction.yml').write_bytes(before)
new='# Sword Battle Royale only: rarer pearls than Crystal Royale, rare totems and tier-2 Launch Pads.\n'+yaml.safe_dump(loot,sort_keys=False)
write(remote,new);assert read(remote)==new.encode()
api('command',{'command':'royale reload'},method='POST');time.sleep(1)
log=read('/logs/latest.log').decode(errors='replace');print('\n'.join(log.splitlines()[-6:]))
assert 'SELF-TEST PASS' in '\n'.join(log.splitlines()[-10:])
assert read('/plugins/BlazeRoyale/loot.yml')==crystal
assert yaml.safe_load(read('/plugins/BMSPearlCooldown/config.yml'))['cooldown-seconds']==3
assert yaml.safe_load(read('/plugins/BlazeRoyale/items.yml'))['anti-pearl-stick']['duration']==10
local=pathlib.Path(r'C:\Users\Kaiser-Fahim\Downloads\BlazeRoyale-Setup-1.0.5\BlazeRoyale-Setup\server\plugins')
(local/'BlazeRoyale/battle-royale-loot.yml').write_text(new,encoding='utf-8',newline='')
(local/'BlazeRoyale/items.yml').write_bytes(read('/plugins/BlazeRoyale/items.yml'))
(local/'BMSPearlCooldown').mkdir(exist_ok=True)
shutil.copyfile('outputs/BMSPearlCooldown-1.0.0.jar',local/'BMSPearlCooldown-1.0.0.jar')
(local/'BMSPearlCooldown/config.yml').write_bytes(read('/plugins/BMSPearlCooldown/config.yml'))
pathlib.Path('work/br-extension/build/battle-royale-loot.yml').write_text(new,encoding='utf-8',newline='')
p=pathlib.Path('outputs/BMS-Battle-Royale-source-and-settings.zip');old=p.read_bytes()
with zipfile.ZipFile(io.BytesIO(old)) as src,zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as dst:
 for n in src.namelist():
  data=src.read(n)
  if n=='settings/battle-royale-loot.yml':data=new.encode()
  elif n=='README.txt':data+=b'\nLaunch Pad is also in tier-2 chests. Pearl amounts/weights reduced only in sword Battle Royale: tier-1 1/w2, tier-2 1/w4, tier-3 1-2/w5, airdrop 2-3/w6. Global Anti-Pearl Stick duration is 10 seconds. Separate BMSPearlCooldown plugin applies 3 seconds between normal pearl throws.\n'
  dst.writestr(n,data)
with zipfile.ZipFile('outputs/BMSPearlCooldown-source-and-config.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in ['BMSPearlCooldown.java','plugin.yml','config.yml']:z.write(pathlib.Path('work/pearl-cooldown')/n,'source/'+n)
 z.write('outputs/BMSPearlCooldown-1.0.0.jar','plugins/BMSPearlCooldown-1.0.0.jar')
 z.writestr('plugins/BMSPearlCooldown/config.yml',read('/plugins/BMSPearlCooldown/config.yml'))
 z.writestr('README.txt','Installed normal pearl throw cooldown: 3 seconds. All worlds/game modes. Longer existing locks are preserved. Anti-Pearl Stick duration is set separately to 10 in BlazeRoyale/items.yml. Manage with /pearlcooldown status|reload|test.\n')
print('Verified: Launch Pad tier2, pearl cooldown3s, stick10s, new BR rarer pearls, Crystal loot unchanged. Local setup and archives updated.')
