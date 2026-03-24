def linear_search(data_array, target_value):
    for index, element in enumerate(data_array):
        if element == target_value:
            return index
    return -1


def binary_search(sorted_array, target_value):
    left_index = 0
    right_index = len(sorted_array) - 1

    while left_index <= right_index:
        middle_index = (left_index + right_index) // 2

        if sorted_array[middle_index] == target_value:
            return middle_index
        elif sorted_array[middle_index] < target_value:
            left_index = middle_index + 1
        else:
            right_index = middle_index - 1

    return -1