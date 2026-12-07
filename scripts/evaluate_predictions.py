import argparse
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
from mst_charge.metrics import evaluate

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Evaluate one city/seed prediction file")
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    with np.load(args.input, allow_pickle=False) as data:
        print(json.dumps(evaluate(data["y_true"], data["y_pred"], data["mask"]), indent=2))
