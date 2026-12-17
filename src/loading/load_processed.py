import polars as pl
import os


def load_processed(dataframes_dict, output_dir):
    for name, df in dataframes_dict.items():
        output_path = os.path.join(
            output_dir,
            f"{name}.parquet"
        )

        df.write_parquet(output_path)

    print("Processed datasets saved successfully!")
