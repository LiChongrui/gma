"""Probe the examples for the 13 new climet pages.

Runs each snippet in its own process against the real ERA5 series shipped with
the site, so that whatever is printed here can be pasted into the page verbatim.
Nothing is written to docs; this is only to shake out wrong arguments.
"""

import os
import subprocess
import sys
import tempfile

PY = r'C:\Users\suppe\anaconda3\python.exe'
DATADIR = r'D:\github\gma\.vuepress\public\data'

WORK = tempfile.mkdtemp(prefix='climetprobe_')
os.makedirs(os.path.join(WORK, 'data'), exist_ok = True)
for _f in ('monthly_ERA5_1991-2020.csv', 'daily_ERA5_1991-2020.csv'):
    src = os.path.join(DATADIR, _f)
    with open(src, 'rb') as a, open(os.path.join(WORK, 'data', _f), 'wb') as b:
        b.write(a.read())

HEAD = ("import sys\n"
        "sys.path.insert(0, r'C:\\Users\\suppe\\anaconda3\\Lib\\site-packages')\n"
        "from gma import climet\n"
        "import numpy as np\n"
        "import csv\n")

MONTHLY = """
with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])
pet = np.array([float(r['et0_fao']) for r in rows])
month = np.array([int(r['date'][5:7]) for r in rows])
"""

DAILY = """
with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
"""

CASES = {}

CASES['Standardize'] = MONTHLY + """
std = climet.index.Standardize(pre, scale=3, periodicity=12, distribution='Gamma')
spi = climet.index.SPI(pre, scale=3, periodicity=12)
print('valid       :', np.isfinite(std).sum())
print('max |diff|  : %.2e' % np.nanmax(np.abs(std - spi)))
print('last 4      :', np.round(std[-4:], 4))
"""

CASES['SPIW'] = """
import csv
with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])

spiw = climet.index.SPIW(pre, a=0.95, n=60, periodicity=365)
print('shape   :', spiw.shape)
print('valid   :', np.isfinite(spiw).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(spiw), np.nanmax(spiw)))
print('last 4  :', np.round(spiw[-4:], 4))
"""

CASES['MCI'] = MONTHLY + """
mci = climet.index.MCI(pre, pet, month=month, periodicity=12)
print('valid   :', np.isfinite(mci).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(mci), np.nanmax(mci)))
print('last 4  :', np.round(mci[-4:], 4))
"""

CASES['EDDI'] = """
import csv
with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pet = np.array([float(r['et0_fao']) for r in rows])

eddi = climet.index.EDDI(pet, scale=30, periodicity=365)
print('valid   :', np.isfinite(eddi).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(eddi), np.nanmax(eddi)))
print('last 4  :', np.round(eddi[-4:], 4))
"""

CASES['RDI'] = MONTHLY + """
rdi = climet.index.RDI(pre, pet, scale=3, periodicity=12)
print('valid   :', np.isfinite(rdi).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(rdi), np.nanmax(rdi)))
print('last 4  :', np.round(rdi[-4:], 4))
"""

CASES['SESR'] = MONTHLY + """
et = np.minimum(pre, pet)
sesr = climet.index.SESR(et, pet, scale=3, periodicity=12)
print('valid   :', np.isfinite(sesr).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(sesr), np.nanmax(sesr)))
print('last 4  :', np.round(sesr[-4:], 4))
"""

CASES['MannKendallTrend'] = MONTHLY + """
res = climet.diagnosis.MannKendallTrend(pre)
print('S       : %.0f' % res.S)
print('Z       : %.4f' % res.Z)
print('p       : %.4f' % res.p)
print('slope   : %.6f mm/month' % res.slope)
print('lag1    : %.4f' % res.lag1)
"""

CASES['MannKendallTrend_tfpw'] = MONTHLY + """
for m in (None, 'TFPW', 'modified'):
    r = climet.diagnosis.MannKendallTrend(pre, method=m)
    print('%-9s Z = %7.4f  p = %.4f' % (str(m), r.Z, r.p))
"""

CASES['MultiChangePoint'] = MONTHLY + """
res = climet.diagnosis.MultiChangePoint(pre, alpha=0.05, min_size=24)
print('loc     :', res.loc)
print('p       :', np.round(res.p, 4))
print('bounds  :', res.bounds)
"""

CASES['PValue'] = MONTHLY + """
p1 = climet.diagnosis.PValue(pre, test='Pettitt', n_sim=1000, seed=1)
p2 = climet.diagnosis.PValue(pre, test='Buishand', method='Q', n_sim=1000, seed=1)
print('Pettitt  : p = %.4f  stat = %.1f  loc = %d' % (p1.p, p1.stat, p1.loc))
print('Buishand : p = %.4f  stat = %.4f  loc = %d' % (p2.p, p2.stat, p2.loc))
"""

CASES['SenSlope'] = MONTHLY + """
res = climet.diagnosis.SenSlope(pre)
print('slope   : %.6f mm/month' % res.slope)
print('lower   : %.6f' % res.lower)
print('upper   : %.6f' % res.upper)
"""

CASES['LinearTrend'] = MONTHLY + """
res = climet.diagnosis.LinearTrend(pre)
print('slope     : %.6f mm/month' % res.slope)
print('intercept : %.4f mm' % res.intercept)
print('t         : %.4f' % res.t)
print('p         : %.4f' % res.p)
"""

CASES['PriestleyTaylor'] = """
import csv
import datetime

with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
prs = np.array([float(r['pres']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])
rhu = np.array([float(r['rh']) for r in rows])

doy = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                              int(r['date'][8:10])).timetuple().tm_yday for r in rows])

et0 = np.asarray(climet.et0.PriestleyTaylor(prs, tmax, tmin, ssh, 43.8256,
                                            doy, 836.0, rhu=rhu)).ravel()
print('shape       :', et0.shape)
print('first 5 days:', et0[:5].round(4))
print('annual mean : %.4f mm/day' % et0.mean())
print('annual sum  : %.1f mm' % et0.sum())
"""

CASES['Makkink'] = """
import csv
import datetime

with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
prs = np.array([float(r['pres']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])

doy = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                              int(r['date'][8:10])).timetuple().tm_yday for r in rows])

et0 = np.asarray(climet.et0.Makkink(prs, tmax, tmin, ssh, 43.8256,
                                    doy, 836.0)).ravel()
print('shape       :', et0.shape)
print('first 5 days:', et0[:5].round(4))
print('annual mean : %.4f mm/day' % et0.mean())
print('annual sum  : %.1f mm' % et0.sum())
"""


def run(code):

    script = os.path.join(WORK, '_cap.py')

    with open(script, 'w', encoding = 'utf-8') as f:
        f.write(HEAD + code)

    p = subprocess.run([PY, '-u', script], cwd = WORK, capture_output = True,
                       text = True, timeout = 900)

    if p.returncode != 0:
        tail = (p.stderr or '').strip().splitlines()
        return '[ERROR] ' + ' | '.join(t.strip() for t in tail[-3:])

    return p.stdout.rstrip('\n')


if __name__ == '__main__':

    only = sys.argv[1] if len(sys.argv) > 1 else None

    for name, code in CASES.items():

        if only and only not in name:
            continue

        print('=' * 12, name)
        print(run(code))
