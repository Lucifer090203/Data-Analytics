from src.dataset_generator import generate_random_dataset
from src.sorting_algorithms import bubble_sort, insertion_sort
from src.search_algorithms import linear_search, binary_search
from src.performance_analyzer import measure_execution_time


def main():
    dataset = generate_random_dataset(1000)

    # Sorting performance
    bubble_time = measure_execution_time(bubble_sort, dataset)
    insertion_time = measure_execution_time(insertion_sort, dataset)

    # Prepare sorted dataset for binary search
    sorted_dataset = insertion_sort(dataset)

    # Searching performance
    target_value = sorted_dataset[len(sorted_dataset) // 2]

    linear_time = measure_execution_time(linear_search, dataset, target_value)
    binary_time = measure_execution_time(binary_search, sorted_dataset, target_value)

    print("=== Performance Analysis ===")
    print(f"Bubble Sort Time: {bubble_time}")
    print(f"Insertion Sort Time: {insertion_time}")
    print(f"Linear Search Time: {linear_time}")
    print(f"Binary Search Time: {binary_time}")


if __name__ == "__main__":
    main()