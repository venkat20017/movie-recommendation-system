import pandas as pd
import numpy as np


def data_preprocess(links,movies,ratings,tags):
    dataset = {
        "movies":movies,
        "links":links,
        "ratings":ratings,
        "tags":tags
    }

    for name, df in dataset.items():
        print(f"\n {name.upper()} DATA")
        print(f"Shape: {df.shape}")
        print(f"Missing values: {df.isnull().sum()}")
        print(f"Duplicated values: {df.duplicated().sum()}")