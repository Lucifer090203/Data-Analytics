import random


def generate_random_dataset(dataset_size=1000):
    generated_dataset = [random.randint(1, 10000) for _ in range(dataset_size)]
    return generated_dataset