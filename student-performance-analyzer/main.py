from src.data_ingestion import load_student_data
from src.performance_metrics import compute_performance_metrics
from src.ranking_engine import rank_students
from src.visualization_module import generate_performance_chart


def main():
    input_file_path = "data/student_scores.csv"
    report_output_path = "outputs/performance_report.txt"
    chart_output_path = "outputs/performance_chart.png"

    dataset_frame = load_student_data(input_file_path)

    processed_dataset = compute_performance_metrics(dataset_frame)

    ranked_dataset = rank_students(processed_dataset)

    # Save report
    with open(report_output_path, "w") as report_file:
        for _, row in ranked_dataset.iterrows():
            report_file.write(
                f"Student {row['student_id']} - Avg: {row['average_score']:.2f}, Rank: {row['rank_position']}\n"
            )

    generate_performance_chart(ranked_dataset, chart_output_path)

    print("Analysis complete. Outputs generated.")


if __name__ == "__main__":
    main()