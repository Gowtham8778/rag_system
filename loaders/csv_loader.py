import pandas as pd

from loaders.base_loader import BaseLoader


class CSVLoader(BaseLoader):
    def load(self, path: str) -> str:
        df = pd.read_csv(path)
        return df.to_string(index=False)
