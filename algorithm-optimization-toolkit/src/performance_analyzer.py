import time


def measure_execution_time(function_reference, *args):
    start_time = time.time()
    function_reference(*args)
    end_time = time.time()

    execution_duration = end_time - start_time
    return execution_duration