from src.csv_analyzer import load_csv_dataset, analyze_csv_data
from src.text_processor import load_text_data
from src.statistics_engine import compute_text_statistics
from src.report_generator import generate_report


def main():
    csv_file_path = "data/user_activity_report.csv"
    text_file_path = "data/input_numbers.txt"
    output_report_path = "outputs/final_report.txt"

    csv_dataset = load_csv_dataset(csv_file_path)
    csv_analysis = analyze_csv_data(csv_dataset)

    text_numbers = load_text_data(text_file_path)
    text_analysis = compute_text_statistics(text_numbers)

    generate_report(csv_analysis, text_analysis, output_report_path)


if __name__ == "__main__":
    main()