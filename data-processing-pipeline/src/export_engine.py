def export_dataset(dataset_frame, output_path):
    dataset_frame.to_csv(output_path, index=False)