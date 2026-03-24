import matplotlib.pyplot as plt


def generate_performance_chart(dataset_frame, output_path):
    x_axis_values = dataset_frame["student_id"]
    y_axis_values = dataset_frame["average_score"]

    plt.figure()
    plt.bar(x_axis_values, y_axis_values)

    plt.xlabel("Student ID")
    plt.ylabel("Average Score")
    plt.title("Student Performance Overview")

    plt.savefig(output_path)
    plt.close()