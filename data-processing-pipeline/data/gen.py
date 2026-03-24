import pandas as pd
import random


def generate_dataset(output_file_path, number_of_rows=50):
    generated_records = []

    for _ in range(number_of_rows):
        record_entry = {
            "feature_one": random.randint(10, 100),
            "feature_two": random.randint(50, 500),
            "feature_three": random.randint(1, 50)
        }
        generated_records.append(record_entry)

    dataset_frame = pd.DataFrame(generated_records)

    dataset_frame.to_csv(output_file_path, index=False)

    print(f"Dataset successfully generated at: {output_file_path}")


def main():
    output_path = "raw_input_dataset.csv"
    generate_dataset(output_path)


if __name__ == "__main__":
    main()