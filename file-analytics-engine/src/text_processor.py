def load_text_data(file_path):
    with open(file_path, "r") as file_handler:
        number_list = [int(line.strip()) for line in file_handler.readlines()]
    return number_list