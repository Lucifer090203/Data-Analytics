import pandas as pd

def load_input_dataset(file_path):
    dataset_frame = pd.read_csv(file_path)
    return dataset_frame