def clean_dataset(dataset_frame):
    processed_frame = dataset_frame.copy()

    # Handle missing values
    processed_frame = processed_frame.dropna()

    return processed_frame