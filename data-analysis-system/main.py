from src.data_loader import load_dataset
from src.preprocessing_engine import clean_dataset
from src.statistical_analysis import compute_statistics
from src.visualization_engine import generate_line_plot

def main():
    input_file_path = "data/input_dataset.csv"
    output_plot_path = "outputs/analysis_plot.png"

    dataset_frame = load_dataset(input_file_path)

    cleaned_dataset = clean_dataset(dataset_frame)

    statistics_output = compute_statistics(cleaned_dataset, cleaned_dataset.columns[0])

    print("Statistical Summary:")
    for metric_name, metric_value in statistics_output.items():
        print(f"{metric_name}: {metric_value}")

    generate_line_plot(
        cleaned_dataset,
        cleaned_dataset.columns[0],
        cleaned_dataset.columns[1],
        output_plot_path
    )

if __name__ == "__main__":
    main()