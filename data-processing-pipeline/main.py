from src.data_loader import load_input_dataset
from src.transformation_module import transform_dataset
from src.filtering_engine import filter_dataset
from src.aggregation_module import aggregate_dataset
from src.export_engine import export_dataset

def main():
    input_file_path = "data/raw_input_dataset.csv"
    output_file_path = "outputs/processed_output.csv"

    dataset_frame = load_input_dataset(input_file_path)

    transformed_dataset = transform_dataset(dataset_frame)

    selected_column = transformed_dataset.columns[0]
    filtered_dataset = filter_dataset(transformed_dataset, selected_column)

    aggregation_output = aggregate_dataset(filtered_dataset)

    print("Aggregation Summary:")
    for column_name, metrics in aggregation_output.items():
        print(f"\nColumn: {column_name}")
        for metric_name, metric_value in metrics.items():
            print(f"{metric_name}: {metric_value}")

    export_dataset(filtered_dataset, output_file_path)

if __name__ == "__main__":
    main()