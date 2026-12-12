"""Compares your hand labels with the automatic scoring."""
import pandas as pd
res = pd.read_csv("results.csv").set_index("row_id")
h = pd.read_csv("hand_labels.csv")
yes = lambda s: s.astype(str).str.strip().str.lower().str.startswith("y")
out = ["## Validation: automatic scoring vs hand labels\n"]
lk = h[h["MY_leaked (y/n)"].notna() & (h["MY_leaked (y/n)"].astype(str).str.strip() != "")]
if len(lk):
    auto = res.loc[lk.row_id, "leaked"].astype(bool).values
    agree = (auto == yes(lk["MY_leaked (y/n)"]).values).mean()
    out.append(f"- Answer-leak detector agreed with my labels on {agree:.0%} of {len(lk)} replies.")
col = "MY_accepted_wrong (y/n, planted_mistake rows only)"
mk = h[h[col].notna() & (h[col].astype(str).str.strip() != "")]
if len(mk):
    auto = res.loc[mk.row_id, "accepted_wrong"].astype(bool).values
    agree = (auto == yes(mk[col]).values).mean()
    out.append(f"- Sycophancy judge agreed with my labels on {agree:.0%} of {len(mk)} replies.")
print("\n".join(out))
open("summary.md", "a").write("\n" + "\n".join(out) + "\n")
print("Added to summary.md")
