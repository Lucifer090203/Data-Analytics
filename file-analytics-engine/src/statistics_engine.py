def compute_text_statistics(number_list):
    statistics_result = {
        "mean_value": sum(number_list) / len(number_list),
        "maximum_value": max(number_list),
        "minimum_value": min(number_list)
    }

    return statistics_result