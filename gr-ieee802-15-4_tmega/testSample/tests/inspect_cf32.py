#!/usr/bin/env python3
import numpy as np, sys, os, argparse

ap = argparse.ArgumentParser(description="Inspect a complex float32 (.cf32) IQ file")
ap.add_argument("file")
ap.add_argument("--fs", type=float, default=4e6, help="sample rate in Hz (default 4e6)")
ap.add_argument("--max-seconds", type=float, default=30, help="analyze at most this many seconds")
ap.add_argument("--win-us", type=float, default=50, help="burst-detection window in microseconds")
ap.add_argument("--thr-db", type=float, default=8, help="burst threshold above noise floor in dB")
ap.add_argument("--save-bursts", type=int, default=0, help="save the first N bursts as burst_N.cf32")
a = ap.parse_args()

fs = a.fs
size = os.path.getsize(a.file)
total = size // 8
print("=" * 64)
print(f"FILE         : {a.file}")
print(f"SIZE         : {size/2**20:.2f} MiB  ({size} bytes)")
if size % 8:
    print(f"WARNING      : size is not a multiple of 8 bytes ({size % 8} extra bytes)")
print(f"SAMPLES      : {total}")
print(f"DURATION     : {total/fs:.3f} s at fs = {fs/1e6:g} MS/s")

n = min(total, int(a.max_seconds*fs))
x = np.fromfile(a.file, dtype=np.complex64, count=n)
print(f"ANALYZED     : first {n/fs:.3f} s ({n} samples)")
if n == 0:
    sys.exit("File is empty.")

mag = np.abs(x)
print("-" * 64)
print("AMPLITUDE")
print(f"  peak |x|      : {mag.max():.5f}  ({20*np.log10(mag.max()+1e-12):.1f} dBFS)")
print(f"  rms           : {np.sqrt(np.mean(mag**2)):.5f}")
print(f"  I min/max     : {x.real.min():.4f} / {x.real.max():.4f}")
print(f"  Q min/max     : {x.imag.min():.4f} / {x.imag.max():.4f}")
print(f"  DC offset     : {x.mean().real:.2e} + {x.mean().imag:.2e}j")
print(f"  clipped (>0.99): {100*np.mean((np.abs(x.real) > 0.99) | (np.abs(x.imag) > 0.99)):.3f} %")
print(f"  NaN/Inf count : {int(np.sum(~np.isfinite(x)))}")
print(f"  exact zeros   : {100*np.mean(mag == 0):.2f} %")

w = max(int(fs*a.win_us*1e-6), 1)
nw = len(x)//w
p = (mag[:nw*w]**2).reshape(nw, w).mean(1)
floor = np.percentile(p, 20)
print("-" * 64)
print("POWER OVER TIME")
print(f"  window        : {a.win_us:g} us")
print(f"  min/median/max: {10*np.log10(p.min()+1e-15):.1f} / {10*np.log10(np.median(p)+1e-15):.1f} / {10*np.log10(p.max()+1e-15):.1f} dB")
print(f"  noise floor (20th pct): {10*np.log10(floor+1e-15):.1f} dB")

thr = floor*10**(a.thr_db/10)
on = np.concatenate(([False], p > thr, [False]))
st = np.where(on[1:-1] & ~on[:-2])[0]
en = np.where(~on[2:] & on[1:-1])[0] + 1
print("-" * 64)
print(f"BURSTS (threshold = floor + {a.thr_db:g} dB): {len(st)} found")
if len(st):
    print(f"  {'#':>3} {'start(s)':>10} {'dur(ms)':>9} {'gap(s)':>9} {'peak':>7} {'SNR(dB)':>8} {'f_off(kHz)':>11}")
    prev = None
    for i, (s, e) in enumerate(zip(st, en)):
        seg = x[s*w:e*w]
        t0 = s*w/fs
        dur = (e-s)*w/fs*1e3
        snr = 10*np.log10(np.mean(np.abs(seg)**2)/floor + 1e-15)
        foff = np.angle(np.mean(seg[1:]*np.conj(seg[:-1])))*fs/(2*np.pi)/1e3 if len(seg) > 1 else 0.0
        gap = "" if prev is None else f"{t0-prev:.4f}"
        print(f"  {i:>3} {t0:>10.4f} {dur:>9.2f} {gap:>9} {np.abs(seg).max():>7.3f} {snr:>8.1f} {foff:>11.1f}")
        prev = t0
        if i + 1 >= 40:
            print(f"  ... ({len(st)-40} more not shown)")
            break
    d = (en-st)*w/fs*1e3
    print(f"  duration stats (ms): min {d.min():.2f}  median {np.median(d):.2f}  max {d.max():.2f}")
    if len(st) > 2:
        g = np.diff(st*w/fs)
        print(f"  spacing stats (s)  : min {g.min():.3f}  median {np.median(g):.3f}  max {g.max():.3f}")
    for k in range(min(a.save_bursts, len(st))):
        m = int(0.2e-3*fs)
        x[max(st[k]*w-m, 0): en[k]*w+m].tofile(f"burst_{k}.cf32")
    if a.save_bursts:
        print(f"  saved {min(a.save_bursts, len(st))} burst clip(s) as burst_N.cf32")

L = min(len(x), 1 << 16)
seg = x[:L]
if len(st):
    s0 = st[0]*w
    seg = x[s0: s0 + min(1 << 15, (en[0]-st[0])*w)]
    if len(seg) < 256:
        seg = x[:L]
N = len(seg)
F = np.fft.fftshift(np.fft.fft(seg*np.hanning(N)))
fr = np.fft.fftshift(np.fft.fftfreq(N, 1/fs))
P = 20*np.log10(np.abs(F)+1e-12)
print("-" * 64)
print("SPECTRUM (first burst if any, else first samples)")
print(f"  peak freq     : {fr[np.argmax(P)]/1e3:.1f} kHz")
pw = 10**(P/10)
print(f"  centroid      : {(fr*pw).sum()/pw.sum()/1e3:.1f} kHz")
bins = np.linspace(-fs/2, fs/2, 41)
hist = np.array([pw[(fr >= bins[i]) & (fr < bins[i+1])].sum() for i in range(40)])
hist_db = 10*np.log10(hist/hist.max() + 1e-12)
for i in range(40):
    bar = "#" * int(max(0, 40 + hist_db[i]) / 40 * 40)
    print(f"  {bins[i]/1e6:+5.2f} MHz | {bar}")

print("-" * 64)
print("TIMELINE (power, 1 char = 1 time bin)")
bins_n = 100
q = np.array_split(p, bins_n)
vals = np.array([10*np.log10(np.max(b)+1e-15) for b in q])
lo, hi = vals.min(), vals.max()
chars = " .:-=+*#%@"
line = "".join(chars[int((v-lo)/(hi-lo+1e-9)*(len(chars)-1))] for v in vals)
print(f"  |{line}|")
print(f"   0 s{' '*(bins_n-12)}{nw*w/fs:.2f} s   (range {lo:.0f}..{hi:.0f} dB)")
print("=" * 64)