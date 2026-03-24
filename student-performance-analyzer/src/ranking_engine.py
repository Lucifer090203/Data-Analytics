def rank_students(dataset_frame):
    ranked_frame = dataset_frame.copy()

    ranked_frame = ranked_frame.sort_values(
        by="average_score",
        ascending=False
    )

    ranked_frame["rank_position"] = range(1, len(ranked_frame) + 1)

    return ranked_frame