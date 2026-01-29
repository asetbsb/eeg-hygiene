def check_recording_leakage(train_records, test_records):
    train_pairs = {(r["subject"], r["recording"]) for r in train_records}
    test_pairs  = {(r["subject"], r["recording"]) for r in test_records}

    overlap = train_pairs & test_pairs

    return {
        "leakage_detected": len(overlap) > 0,
        "overlapping_subject_recordings": list(overlap)
    }
