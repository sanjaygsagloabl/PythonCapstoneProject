
def add_features(df):
    df["is_error"] = (df["severity"] == 2).astype(int)
    df["high_duration"] = (df["duration_ms"] > 5000).astype(int)
    return df
