import pandas as pd
import random


def generate_analysis_dataset(output_file_path, number_of_rows=50):
    generated_records = []

    for index in range(number_of_rows):
        record_entry = {
            "time_step": index + 1,
            "measurement_value": random.randint(10, 100),
            "secondary_metric": random.randint(50, 150)
        }
        generated_records.append(record_entry)

    dataset_frame = pd.DataFrame(generated_records)

    dataset_frame.to_csv(output_file_path, index=False)

    print(f"Dataset successfully generated at: {output_file_path}")


def main():
    output_path = "input_dataset.csv"
    generate_analysis_dataset(output_path)


if __name__ == "__main__":
    main()