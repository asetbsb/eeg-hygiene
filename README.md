# EEG Dataset Hygiene & Leakage Detection Tool

This project provides a lightweight Python tool to detect common data leakage
issues in seizure EEG experiments using the CHB-MIT and Siena scalp EEG datasets.

## What it checks
- Subject-wise leakage (train/test contamination)
- Recording-level leakage
- Temporal window overlap leakage
- Suspicious performance indicators

## Why this matters
Improper dataset splitting is one of the most common sources of inflated
performance in EEG-based seizure detection. This tool helps ensure
methodologically sound and reproducible experiments.

## Supported datasets
- CHB-MIT Scalp EEG
- Siena Scalp EEG

## Scope and Limitations
This tool operates on EEG window metadata and does not process raw EEG signals.
It is intended for experimental validation and methodological inspection,
not for clinical diagnosis.

## Example usage
```bash
python examples/bad_split_demo.py
python examples/good_split_demo.py


