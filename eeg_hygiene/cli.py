import argparse
from eeg_hygiene.checks import check_subject_leakage
from eeg_hygiene.reports import generate_report


def main():
    parser = argparse.ArgumentParser(
        description="EEG Subject Leakage Detection Tool"
    )

    parser.add_argument(
        "--train-subjects",
        nargs="+",
        required=True,
        help="List of training subject IDs"
    )

    parser.add_argument(
        "--test-subjects",
        nargs="+",
        required=True,
        help="List of test subject IDs"
    )

    args = parser.parse_args()

    results = {
        "subject_leakage": check_subject_leakage(
            args.train_subjects,
            args.test_subjects
        )
    }

    generate_report(results)
