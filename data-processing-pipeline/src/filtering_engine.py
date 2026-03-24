def filter_dataset(dataset_frame, column_name):
    filtered_frame = dataset_frame[dataset_frame[column_name] > dataset_frame[column_name].mean()]
    return filtered_frame