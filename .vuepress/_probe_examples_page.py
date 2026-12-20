"""Validate the five cross-function examples of the Examples page."""

import os
import subprocess
import tempfile

PY = r'C:\Users\suppe\anaconda3\python.exe'
DATADIR = r'D:\github\gma\.vuepress\public\data'

WORK = tempfile.mkdtemp(prefix = 'climetex_')
os.makedirs(os.path.join(WORK, 'data'), exist_ok = True)

for _f in ('monthly_ERA5_1991-2020.csv', 'daily_ERA5_1991-2020.csv'):
    with open(os.path.join(DATADIR, _f), 'rb') as a, open(os.path.join(WORK, 'data', _f), 'wb') as b:
        b.write(a.read())

HEAD = (
    "import sys\n"
    "sys.path.insert(0, r'C:\\Users\\suppe\\anaconda3\\Lib\\site-packages')\n"
    "from gma import climet\n"
    "import numpy as np\n"
    "import csv\n"
    "import datetime\n"
)

PRE = """
with open('data/monthly_ERA5_1991-2020.csv', newline = '', encoding = 'utf-8') as f:
    rows = list(csv.DictReader(f))
pre = np.array([float(r['pr']) for r in rows])
pet = np.array([float(r['et0_fao']) for r in rows])
"""

DAILY = """
with open('data/daily_ERA5_1991-2020.csv', newline = '', encoding = 'utf-8') as f:
    drows = list(csv.DictReader(f))
dpre = np.array([float(r['pr']) for r in drows])
dpet = np.array([float(r['et0_fao']) for r in drows])
dmonth = np.array([int(r['date'][5:7]) for r in drows])
prs = np.array([float(r['pres']) for r in drows])
win = np.array([float(r['wind']) for r in drows])
tmax = np.array([float(r['tmax']) for r in drows])
tmin = np.array([float(r['tmin']) for r in drows])
rhu = np.array([float(r['rh']) for r in drows])
ssh = np.array([float(r['ssh']) for r in drows])
doy = np.array([datetime.date(int(r['date'][:4]), int(r['date'][5:7]),
                              int(r['date'][8:10])).timetuple().tm_yday for r in drows])
"""

EX1 = PRE + """
spi = np.asarray(climet.index.SPI(pre, scale = 3, periodicity = 12)).ravel()

dry = spi < -1.0
start, best_start, best_len = None, -1, 0
for i, flag in enumerate(dry):
    if flag and start is None:
        start = i
    elif not flag and start is not None:
        if i - start > best_len:
            best_start, best_len = start, i - start
        start = None
if start is not None and len(dry) - start > best_len:
    best_start, best_len = start, len(dry) - start

seg = spi[best_start:best_start + best_len]
print('longest run : %d months' % best_len)
print('period      : %s to %s' % (rows[best_start]['date'], rows[best_start + best_len - 1]['date']))
print('minimum     : %.3f' % seg.min())
print('dry months  : %d of %d (%.0f%%)' % (dry.sum(), np.isfinite(spi).sum(),
                                          100 * dry.sum() / np.isfinite(spi).sum()))
"""

EX2 = PRE + """
rng = np.random.default_rng(0)
sites = np.column_stack([pre,
                         pre * rng.uniform(0.7, 1.3, pre.size),
                         pre + 15.0])

spi = np.asarray(climet.index.SPI(sites, axis = 0, scale = 3, periodicity = 12))
print('shape :', spi.shape)

for k, name in enumerate(['base    ', 'jittered', 'plus 15 ']):
    col = spi[:, k]
    print('%s : min %.3f at %s' % (name, np.nanmin(col), rows[int(np.nanargmin(col))]['date']))

scaled = np.asarray(climet.index.SPI(pre * 1.4, scale = 3, periodicity = 12)).ravel()
print('linear scaling 1.4 changes SPI by %.2e' % np.nanmax(np.abs(scaled - spi[:, 0])))
"""

EX3 = PRE + """
yearly = pre.reshape(30, 12).sum(axis = 1)

trend = climet.diagnosis.MannKendallTrend(yearly)
sen = climet.diagnosis.SenSlope(yearly)
mcp = climet.diagnosis.MultiChangePoint(yearly, alpha = 0.05, min_size = 8)

print('MannKendallTrend : Z %.4f  p %.4f' % (trend.Z, trend.p))
print('SenSlope         : %.4f mm/year [%.4f, %.4f]' % (sen.slope, sen.lower, sen.upper))
print('MultiChangePoint : loc', mcp.loc, ' p', np.round(mcp.p, 4))
print('bounds           :', mcp.bounds)
"""

EX4 = DAILY + """
pm = np.asarray(climet.et0.PenmanMonteith(prs, win, tmax, tmin, rhu, ssh,
                                          43.8256, doy, 836.0)).ravel()
pt = np.asarray(climet.et0.PriestleyTaylor(prs, tmax, tmin, ssh, 43.8256, doy, 836.0)).ravel()
mk = np.asarray(climet.et0.Makkink(prs, tmax, tmin, ssh, 43.8256, doy, 836.0)).ravel()
hg = np.asarray(climet.et0.Hargreaves(tmax, tmin, lat = 43.8256, start_year = 1991)).ravel()

print('%-16s %8s %8s %8s' % ('method', 'mean', 'sum', 'July'))
for name, arr in [('PenmanMonteith', pm), ('PriestleyTaylor', pt), ('Makkink', mk), ('Hargreaves', hg)]:
    print('%-16s %8.4f %8.1f %8.4f' % (name, arr.mean(), arr.sum(), arr[181:212].mean()))
"""

EX5 = DAILY + """
pm = np.asarray(climet.et0.PenmanMonteith(prs, win, tmax, tmin, rhu, ssh,
                                          43.8256, doy, 836.0)).ravel()

eddi = np.asarray(climet.index.EDDI(pm, scale = 30, periodicity = 365)).ravel()
mci = np.asarray(climet.index.MCI(dpre, pm, month = dmonth, periodicity = 365)).ravel()

i = int(np.nanargmin(mci))
print('MCI min      : %.3f at %s' % (mci[i], drows[i]['date']))
print('EDDI same day: %.3f' % eddi[i])
print('EDDI min     : %.3f at %s' % (np.nanmin(eddi), drows[int(np.nanargmin(eddi))]['date']))
print('corr(MCI, EDDI) : %.3f' % np.corrcoef(mci[np.isfinite(mci) & np.isfinite(eddi)],
                                            eddi[np.isfinite(mci) & np.isfinite(eddi)])[0, 1])
"""

CASES = [('ex1', EX1), ('ex2', EX2), ('ex3', EX3), ('ex4', EX4), ('ex5', EX5)]

for name, code in CASES:
    script = os.path.join(WORK, '_%s.py' % name)

    with open(script, 'w', encoding = 'utf-8') as f:
        f.write(HEAD + code)

    p = subprocess.run([PY, '-u', script], cwd = WORK, capture_output = True, text = True, timeout = 900)

    print('=' * 10, name)
    print(p.stdout.rstrip('\n') if p.returncode == 0 else '[ERROR] ' + (p.stderr or '')[-1200:])
