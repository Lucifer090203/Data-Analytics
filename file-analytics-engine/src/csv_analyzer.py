import pandas as pd


def load_csv_dataset(file_path):
    dataset_frame = pd.read_csv(file_path)
    return dataset_frame


def analyze_csv_data(dataset_frame):
    analysis_result = {}

    for column_name in dataset_frame.columns:
        if dataset_frame[column_name].dtype != "object":
            analysis_result[column_name] = {
                "mean_value": dataset_frame[column_name].mean(),
                "max_value": dataset_frame[column_name].max(),
                "min_value": dataset_frame[column_name].min()
            }

    return analysis_result