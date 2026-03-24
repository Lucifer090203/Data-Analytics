import pandas as pd


def load_student_data(file_path):
    dataset_frame = pd.read_csv(file_path)
    return dataset_frame