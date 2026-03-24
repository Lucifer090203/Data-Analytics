import matplotlib.pyplot as plt

def generate_line_plot(dataset_frame, x_column, y_column, output_path):
    x_axis_values = dataset_frame[x_column]
    y_axis_values = dataset_frame[y_column]

    plt.figure()
    plt.plot(x_axis_values, y_axis_values)

    plt.xlabel(x_column)
    plt.ylabel(y_column)
    plt.title("Data Visualization Plot")

    plt.savefig(output_path)
    plt.close()