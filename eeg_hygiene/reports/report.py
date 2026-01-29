def generate_report(results):
    print("\nEEG DATASET HYGIENE REPORT")
    print("=" * 40)

    for section, content in results.items():
        print(f"\n[{section.upper()}]")
        if isinstance(content, dict):
            for k, v in content.items():
                print(f"{k}: {v}")
        else:
            print(content)
