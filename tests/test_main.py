import sys
import os
import pandas as pd

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), '../src')
    )
)

from main import load_and_process_data


def test_no_duplicates():
    original = pd.read_csv("data/dataset.csv")

    df = load_and_process_data(
        "data/dataset.csv",
        "data/test_processed_dataset.csv"
    )

    assert df.duplicated().sum() == 0, \
        "Duplicate rows were not fully removed"

    assert len(df) == len(original) - original.duplicated().sum(), \
        "Incorrect number of rows after duplicate removal"

    assert list(df.columns) == list(original.columns), \
        "Original columns were not preserved"

    assert os.path.isfile("data/test_processed_dataset.csv"), \
        "Processed dataset file was not created"
