from panel import *
import yaml,time,re
for _ in range(20):
 if api('resources')['attributes']['current_state']=='running':break
 time.sleep(2)
plugin='/plugins/BMSPearlCooldown/config.yml'
before=read(plugin);cooldown=yaml.safe_load(before);cooldown['cooldown-seconds']=3
pathlib.Path('work/pearl-cooldown/active-config.yml').write_text(yaml.safe_dump(cooldown,sort_keys=False),encoding='utf-8')
write(plugin,yaml.safe_dump(cooldown,sort_keys=False))
p='/plugins/BlazeRoyale/items.yml';original=read(p);items=yaml.safe_load(original)
print('Old stick duration:',items['anti-pearl-stick']['duration'])
items['anti-pearl-stick']['duration']=10
new=yaml.safe_dump(items,sort_keys=False,allow_unicode=True)
pathlib.Path('work/pearl-cooldown/items-before.yml').write_bytes(original)
pathlib.Path('work/pearl-cooldown/items-updated.yml').write_text(new,encoding='utf-8')
write(p,new)
api('command',{'command':'pearlcooldown reload'},method='POST')
api('command',{'command':'royale reload'},method='POST')
time.sleep(1)
api('command',{'command':'pearlcooldown test'},method='POST')
print('Set normal throw cooldown to 3 seconds and anti-pearl block to 10 seconds; reloads and tests sent')
print('\n'.join(read('/logs/latest.log').decode(errors='replace').splitlines()[-12:]))
