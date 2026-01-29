class CHBMITMeta:
    """
    Minimal metadata representation for CHB-MIT EEG windows
    """

    def __init__(self, records):
        """
        records: list of dicts
        {
          "subject": "chb01",
          "recording": "chb01_03.edf",
          "start": float,
          "end": float
        }
        """
        self.records = records

    def subjects(self):
        return [r["subject"] for r in self.records]

    def recordings(self):
        return [r["recording"] for r in self.records]

    def windows(self):
        return self.records
