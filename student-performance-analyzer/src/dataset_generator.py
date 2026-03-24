import pandas as pd
import random


def generate_student_dataset(output_file_path, number_of_students=50):
    generated_records = []

    for student_id in range(1, number_of_students + 1):
        record_entry = {
            "student_id": student_id,
            "math_score": random.randint(40, 100),
            "science_score": random.randint(40, 100),
            "english_score": random.randint(40, 100)
        }
        generated_records.append(record_entry)

    dataset_frame = pd.DataFrame(generated_records)
    dataset_frame.to_csv(output_file_path, index=False)

    print(f"Dataset generated at: {output_file_path}")


def main():
    generate_student_dataset("data/student_scores.csv")


if __name__ == "__main__":
    main()