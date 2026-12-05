from panel import *
import time
for _ in range(25):
 log=read('/logs/latest.log').decode(errors='replace')
 if 'Normal ender pearl cooldown enabled server-wide' in log:break
 if 'Error occurred while enabling BMSPearlCooldown' in log:raise RuntimeError(log[-6000:])
 time.sleep(2)
print('\n'.join(line for line in log.splitlines() if any(s in line for s in ['BMSPearlCooldown','BMS Profiles','Done ('])))
print('STATE',api('resources')['attributes']['current_state'])
