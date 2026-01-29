from eeg_hygiene.datasets.siena import SienaMeta
from eeg_hygiene.checks.subject_leakage import check_subject_leakage
from eeg_hygiene.reports.report import generate_report

train = SienaMeta([
    {"subject": "PN00", "recording": "PN00-1.edf", "start": 0, "end": 2},
])

test = SienaMeta([
    {"subject": "PN01", "recording": "PN01-1.edf", "start": 0, "end": 2},
])

results = {
    "subject_leakage": check_subject_leakage(
        train.subjects(), test.subjects()
    )
}

generate_report(results)
