def compute_statistics(dataset_frame, column_name):
    target_series = dataset_frame[column_name]

    statistics_result = {
        "mean_value": target_series.mean(),
        "maximum_value": target_series.max(),
        "minimum_value": target_series.min(),
        "standard_deviation": target_series.std()
    }

    return statistics_result