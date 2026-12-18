from analyze import duplicates_labels, nulls_labels, dates_labels


def format_labels(labels):
    return " | ".join(f"{name} {label}" for name, label in labels.items())


print("FAULT LINE REPORT")
print()
print("Report: revenue by customer (report.sql)")
print("  Damage: duplicates     ", format_labels(duplicates_labels()))
print("  Damage: NULLs          ", format_labels(nulls_labels()))
print()
print("Report: revenue by month (report_monthly.sql)")
print("  Damage: shifted dates  ", format_labels(dates_labels()))