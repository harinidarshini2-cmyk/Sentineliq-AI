from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
rng = np.random.default_rng(42)
n = 5000
labels = rng.choice([0, 1], size=n, p=[0.78, 0.22])
rows = []
for y in labels:
    if y == 0:
        vals = [
            rng.exponential(25), rng.lognormal(7, 1), rng.lognormal(7, 1),
            rng.poisson(90), rng.poisson(0.3), rng.poisson(3),
            rng.gamma(2, 2)
        ]
    else:
        vals = [
            rng.exponential(80), rng.lognormal(9, 1.4), rng.lognormal(5, 1.2),
            rng.poisson(450), rng.poisson(7) + 1, rng.poisson(18) + 2,
            rng.gamma(5, 14) + 15
        ]
    rows.append(vals + [y])
df = pd.DataFrame(rows, columns=[
    "duration", "src_bytes", "dst_bytes", "packet_count",
    "failed_logins", "unique_dst_ports", "connection_rate", "label"
])
out = ROOT / "data" / "demo_network_events.csv"
df.to_csv(out, index=False)
print(f"Created {len(df)} synthetic demo rows at {out}")
print("Synthetic data is for software testing only, not real-world performance claims.")
