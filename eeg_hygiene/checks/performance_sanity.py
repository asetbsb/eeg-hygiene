def performance_sanity_check(accuracy, n_subjects, window_overlap_ratio):
    warnings = []

    if accuracy > 0.98 and n_subjects < 10:
        warnings.append(
            "Suspiciously high accuracy given small number of subjects."
        )

    if window_overlap_ratio > 0.5:
        warnings.append(
            "High window overlap may artificially inflate performance."
        )

    return warnings
