class SienaMeta:
    """
    Minimal metadata representation for Siena Scalp EEG windows
    """

    def __init__(self, records):
        self.records = records

    def subjects(self):
        return [r["subject"] for r in self.records]

    def recordings(self):
        return [r["recording"] for r in self.records]

    def windows(self):
        return self.records
