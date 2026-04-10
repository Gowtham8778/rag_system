from bs4 import BeautifulSoup

from loaders.base_loader import BaseLoader


class HTMLLoader(BaseLoader):
    def load(self, path: str) -> str:
        with open(path, "r", encoding="utf-8") as f:
            soup = BeautifulSoup(f, "html.parser")
        return soup.get_text(separator="\n")
