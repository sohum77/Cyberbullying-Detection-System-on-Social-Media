# view_dataset_pretty.py
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "cyberbullying_dataset.csv"

# Load
df = pd.read_csv(DATA, dtype=str)

# Normalize column names (common names: text, headline, message)
if "headline" in df.columns:
    text_col = "headline"
elif "text" in df.columns:
    text_col = "text"
elif "message" in df.columns:
    text_col = "message"
else:
    # pick first non-label column
    cols = [c for c in df.columns if c.lower() not in ("label","labels","target")]
    text_col = cols[0] if cols else df.columns[0]

# Label column detection
label_col = None
for c in df.columns:
    if c.lower() in ("label","labels","target"):
        label_col = c
        break

# If no label column found, try to guess last column
if label_col is None and len(df.columns) >= 2:
    label_col = df.columns[-1]

# Truncate long texts for display
def short(s, n=100):
    s = "" if pd.isna(s) else str(s)
    return (s[:n-3] + "...") if len(s) > n else s

df_display = df[[text_col, label_col]].copy() if label_col else df[[text_col]].copy()
df_display.columns = ["text", "label"] if label_col else ["text"]
df_display["text"] = df_display["text"].apply(lambda x: short(x, n=120))

# map numeric label values to human readable
def map_label(x):
    if pd.isna(x): return "UNKNOWN"
    s = str(x).strip()
    if s in ("-1","-1.0","-1.00"): return "bullying"
    if s in ("0","0.0","0.00"): return "clean"
    if s.lower() in ("bully","bullying","abuse","toxic","hate","1","1.0"): return "bullying"
    return s

if label_col:
    df_display["label"] = df_display["label"].apply(map_label)

# Print header and table
print("\n--- Preview of Dataset (first 10 rows) ---\n")
print(df_display.head(10).to_string(index=False))

# Also save a small CSV snapshot (optional)
SNAP = BASE / "Screenshots" / "09_dataset_snapshot_preview.csv"
SNAP.parent.mkdir(parents=True, exist_ok=True)
df_display.head(10).to_csv(SNAP, index=False)
print(f"\nSaved a small CSV snapshot to: {SNAP}\n")
