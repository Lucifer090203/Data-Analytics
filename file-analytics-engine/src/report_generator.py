def generate_report(csv_analysis, text_analysis, output_file_path):
    with open(output_file_path, "w") as report_file:

        report_file.write("=== CSV DATA ANALYSIS ===\n")
        for column_name, metrics in csv_analysis.items():
            report_file.write(f"\nColumn: {column_name}\n")
            for metric_name, metric_value in metrics.items():
                report_file.write(f"{metric_name}: {metric_value}\n")

        report_file.write("\n=== TEXT DATA ANALYSIS ===\n")
        for metric_name, metric_value in text_analysis.items():
            report_file.write(f"{metric_name}: {metric_value}\n")

    print(f"Report generated at: {output_file_path}")