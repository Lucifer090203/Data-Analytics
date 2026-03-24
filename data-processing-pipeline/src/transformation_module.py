def transform_dataset(dataset_frame):
    transformed_frame = dataset_frame.copy()

    # Example transformation: create derived columns
    for column_name in transformed_frame.columns:
        if transformed_frame[column_name].dtype != "object":
            transformed_frame[f"{column_name}_scaled"] = transformed_frame[column_name] * 2

    return transformed_frame