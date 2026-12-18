import os
import re

def next_name(prefix="tx_rx", d="/home/tmega/Tese/gr-ieee802-15-4_tmega/testSample", ext=".cfile", width=3):
    os.makedirs(d, exist_ok=True)
    pat = re.compile(rf"^{re.escape(prefix)}_(\d+){re.escape(ext)}$")
    nums = [int(m.group(1)) for f in os.listdir(d) if (m := pat.match(f))]
    n = max(nums, default=0) + 1
    return os.path.join(d, f"{prefix}_{n:0{width}d}{ext}")

# this module will be imported in the into your flowgraph