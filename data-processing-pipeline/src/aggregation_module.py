def aggregate_dataset(dataset_frame):
    aggregation_result = {}

    for column_name in dataset_frame.columns:
        if dataset_frame[column_name].dtype != "object":
            aggregation_result[column_name] = {
                "mean_value": dataset_frame[column_name].mean(),
                "sum_value": dataset_frame[column_name].sum()
            }

    return aggregation_result