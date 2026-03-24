def compute_performance_metrics(dataset_frame):
    processed_frame = dataset_frame.copy()

    processed_frame["average_score"] = (
        processed_frame["math_score"] +
        processed_frame["science_score"] +
        processed_frame["english_score"]
    ) / 3

    return processed_frame