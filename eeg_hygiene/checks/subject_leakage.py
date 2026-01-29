def check_subject_leakage(train_subjects, test_subjects):
    overlap = set(train_subjects) & set(test_subjects)

    return {
        "leakage_detected": len(overlap) > 0,
        "overlapping_subjects": list(overlap)
    }
