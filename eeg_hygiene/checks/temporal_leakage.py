def check_temporal_leakage(train_windows, test_windows):
    overlaps = []

    for tw in train_windows:
        for sw in test_windows:
            if tw["recording"] != sw["recording"]:
                continue

            if not (tw["end"] <= sw["start"] or sw["end"] <= tw["start"]):
                overlaps.append({
                    "recording": tw["recording"],
                    "train_window": (tw["start"], tw["end"]),
                    "test_window": (sw["start"], sw["end"])
                })

    return {
        "leakage_detected": len(overlaps) > 0,
        "overlaps": overlaps
    }
