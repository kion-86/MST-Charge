import numpy as np


def evaluate(y_true, y_pred, mask):
    """Evaluate valid observations in physical kWh for one city and seed."""
    y, p, m = np.asarray(y_true), np.asarray(y_pred), np.asarray(mask)
    if y.shape != p.shape or y.shape != m.shape or m.dtype != np.bool_:
        raise ValueError("Expected identical shapes and a boolean mask")
    y, p = y[m].astype(np.float64), p[m].astype(np.float64)
    if not y.size or not np.isfinite(y).all() or not np.isfinite(p).all():
        raise ValueError("Empty or non-finite valid observations")
    denom = np.abs(y).sum()
    if denom == 0:
        raise ValueError("WAPE is undefined for zero total absolute demand")
    err = p - y
    return {"WAPE": float(100 * np.abs(err).sum() / denom),
            "MAE": float(np.abs(err).mean()),
            "RMSE": float(np.sqrt(np.square(err).mean())),
            "n_valid": int(y.size)}
