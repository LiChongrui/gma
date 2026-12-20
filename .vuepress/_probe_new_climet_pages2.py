"""Second probe round: the arguments that needed adjusting.

MCI is a daily-scale composite (its internal windows are 60/90/150 days), so it
must be fed the daily series with periodicity=365 rather than the monthly one.
EDDI and SESR are shown away from the tail, where the winter ratio is constant.
"""

import os
import subprocess
import tempfile

PY = r'C:\Users\suppe\anaconda3\python.exe'
DATADIR = r'D:\github\gma\.vuepress\public\data'

WORK = tempfile.mkdtemp(prefix='climetprobe2_')
os.makedirs(os.path.join(WORK, 'data'), exist_ok = True)
for _f in ('monthly_ERA5_1991-2020.csv', 'daily_ERA5_1991-2020.csv'):
    with open(os.path.join(DATADIR, _f), 'rb') as a, open(os.path.join(WORK, 'data', _f), 'wb') as b:
        b.write(a.read())

HEAD = ("import sys\n"
        "sys.path.insert(0, r'C:\\Users\\suppe\\anaconda3\\Lib\\site-packages')\n"
        "from gma import climet\n"
        "import numpy as np\n"
        "import csv\n")

DAILY_ALL = """
with open('data/daily_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])
pet = np.array([float(r['et0_fao']) for r in rows])
month = np.array([int(r['date'][5:7]) for r in rows])
"""

MONTHLY = """
with open('data/monthly_ERA5_1991-2020.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])
pet = np.array([float(r['et0_fao']) for r in rows])
"""

CASES = {}

CASES['MCI_daily'] = DAILY_ALL + """
mci = climet.index.MCI(pre, pet, month=month, periodicity=365)
print('valid   :', np.isfinite(mci).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(mci), np.nanmax(mci)))
print('last 4  :', np.round(mci[-4:], 4))
"""

CASES['EDDI_mid'] = DAILY_ALL + """
eddi = climet.index.EDDI(pet, scale=30, periodicity=365)
print('valid   :', np.isfinite(eddi).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(eddi), np.nanmax(eddi)))
print('day 29-33:', np.round(eddi[29:34], 4))
"""

CASES['SESR_mid'] = MONTHLY + """
et = np.minimum(pre, pet)
sesr = climet.index.SESR(et, pet, scale=3, periodicity=12)
print('valid   :', np.isfinite(sesr).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(sesr), np.nanmax(sesr)))
print('last 4  :', np.round(sesr[-4:], 4))
"""

CASES['MKT_yearly'] = MONTHLY + """
yearly = pre.reshape(30, 12).sum(axis = 1)
res = climet.diagnosis.MannKendallTrend(yearly)
print('S       : %.0f' % res.S)
print('Z       : %.4f' % res.Z)
print('p       : %.4f' % res.p)
print('slope   : %.4f mm/year' % res.slope)
print('lag1    : %.4f' % res.lag1)
"""

CASES['PT_final'] = DAILY_ALL + """
import datetime
doy = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                              int(r['date'][8:10])).timetuple().tm_yday for r in rows])
prs = np.array([float(r['pres']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])

et0 = np.asarray(climet.et0.PriestleyTaylor(prs, tmax, tmin, ssh, 43.8256,
                                            doy, 836.0)).ravel()
print('shape       :', et0.shape)
print('annual mean : %.4f mm/day' % et0.mean())
print('annual sum  : %.1f mm' % et0.sum())
print('July mean   : %.4f mm/day' % et0[181:212].mean())
print('days < 0    : %d' % int((et0 < 0).sum()))
"""

CASES['MK_final'] = DAILY_ALL + """
import datetime
doy = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                              int(r['date'][8:10])).timetuple().tm_yday for r in rows])
prs = np.array([float(r['pres']) for r in rows])
tmax = np.array([float(r['tmax']) for r in rows])
tmin = np.array([float(r['tmin']) for r in rows])
ssh = np.array([float(r['ssh']) for r in rows])

et0 = np.asarray(climet.et0.Makkink(prs, tmax, tmin, ssh, 43.8256, doy, 836.0)).ravel()
print('shape       :', et0.shape)
print('annual mean : %.4f mm/day' % et0.mean())
print('annual sum  : %.1f mm' % et0.sum())
print('July mean   : %.4f mm/day' % et0[181:212].mean())
print('days < 0    : %d' % int((et0 < 0).sum()))
"""

CASES['LinearTrend_p'] = MONTHLY + """
res = climet.diagnosis.LinearTrend(pre)
print('slope     : %.6f mm/month' % res.slope)
print('intercept : %.4f mm' % res.intercept)
print('t         : %.4f' % res.t)
print('p         : %.2e' % res.p)
"""

CASES['MCP_final'] = MONTHLY + """
res = climet.diagnosis.MultiChangePoint(pre, alpha=0.05, min_size=24)
print('loc     :', res.loc)
print('p       :', np.round(res.p, 4))
print('bounds  :', res.bounds)
"""

CASES['SPIW_final'] = DAILY_ALL + """
spiw = climet.index.SPIW(pre, a=0.95, n=60, periodicity=365)
print('shape   :', spiw.shape)
print('valid   :', np.isfinite(spiw).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(spiw), np.nanmax(spiw)))
print('last 4  :', np.round(spiw[-4:], 4))
"""

CASES['Standardize_final'] = MONTHLY + """
std = climet.index.Standardize(pre, scale=3, periodicity=12, distribution='Gamma')
spi = climet.index.SPI(pre, scale=3, periodicity=12)
print('valid       :', np.isfinite(std).sum())
print('max |diff|  : %.2e' % np.nanmax(np.abs(std - spi)))
print('last 4      :', np.round(std[-4:], 4))
"""

CASES['RDI_final'] = MONTHLY + """
rdi = climet.index.RDI(pre, pet, scale=3, periodicity=12)
print('valid   :', np.isfinite(rdi).sum())
print('range   : %.3f ~ %.3f' % (np.nanmin(rdi), np.nanmax(rdi)))
print('last 4  :', np.round(rdi[-4:], 4))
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
    for name, code in CASES.items():
        print('=' * 12, name)
        print(run(code))
