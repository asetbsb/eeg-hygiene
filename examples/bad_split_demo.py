from eeg_hygiene.datasets.chbmit import CHBMITMeta
from eeg_hygiene.checks.subject_leakage import check_subject_leakage
from eeg_hygiene.checks.recording_leakage import check_recording_leakage
from eeg_hygiene.checks.temporal_leakage import check_temporal_leakage
from eeg_hygiene.reports.report import generate_report

train = CHBMITMeta([
    {"subject": "chb01", "recording": "chb01_03.edf", "start": 0, "end": 2},
    {"subject": "chb02", "recording": "chb02_01.edf", "start": 2, "end": 4},
])

test = CHBMITMeta([
    {"subject": "chb02", "recording": "chb02_01.edf", "start": 3, "end": 5},
])

results = {
    "subject_leakage": check_subject_leakage(
        train.subjects(), test.subjects()
    ),
    "recording_leakage": check_recording_leakage(
        train.recordings(), test.recordings()
    ),
    "temporal_leakage": check_temporal_leakage(
        train.windows(), test.windows()
    ),
}

generate_report(results)
