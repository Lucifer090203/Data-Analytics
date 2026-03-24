def bubble_sort(input_array):
    data_array = input_array.copy()
    array_length = len(data_array)

    for i in range(array_length):
        for j in range(0, array_length - i - 1):
            if data_array[j] > data_array[j + 1]:
                data_array[j], data_array[j + 1] = data_array[j + 1], data_array[j]

    return data_array


def insertion_sort(input_array):
    data_array = input_array.copy()

    for index in range(1, len(data_array)):
        current_value = data_array[index]
        previous_index = index - 1

        while previous_index >= 0 and current_value < data_array[previous_index]:
            data_array[previous_index + 1] = data_array[previous_index]
            previous_index -= 1

        data_array[previous_index + 1] = current_value

    return data_array