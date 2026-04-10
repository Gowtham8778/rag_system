import os

from loaders.csv_loader import CSVLoader
from loaders.html_loader import HTMLLoader
from loaders.pdf_loader import PDFLoader
from loaders.text_loader import TextLoader


class LoaderFactory:
    @staticmethod
    def get_loader(file_path: str):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"{file_path} does not exist")

        ext = os.path.splitext(file_path)[1].lower()

        if ext == ".pdf":
            return PDFLoader()
        if ext == ".csv":
            return CSVLoader()
        if ext in [".html", ".htm"]:
            return HTMLLoader()
        if ext in [".txt", ".md"]:
            return TextLoader()

        raise ValueError(f"Unsupported file type: {ext}")
