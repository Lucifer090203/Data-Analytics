import pandas as pd
import random


def generate_csv_dataset(csv_output_path, number_of_records=50):
    generated_rows = []

    for user_id in range(1, number_of_records + 1):
        row_entry = {
            "user_id": user_id,
            "session_duration": random.randint(5, 120),
            "pages_visited": random.randint(1, 20),
            "purchase_value": random.randint(0, 500)
        }
        generated_rows.append(row_entry)

    dataset_frame = pd.DataFrame(generated_rows)
    dataset_frame.to_csv(csv_output_path, index=False)


def generate_text_dataset(text_output_path, number_of_values=50):
    with open(text_output_path, "w") as file_handler:
        for _ in range(number_of_values):
            random_value = random.randint(10, 100)
            file_handler.write(str(random_value) + "\n")


def main():
    generate_csv_dataset("user_activity_report.csv")
    generate_text_dataset("input_numbers.txt")

    print("Datasets generated successfully.")


if __name__ == "__main__":
    main()