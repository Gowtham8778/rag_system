from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict
from marker.output import text_from_rendered

from loaders.base_loader import BaseLoader


class PDFLoader(BaseLoader):
    def load(self, path: str) -> str:
        converter = PdfConverter(artifact_dict=create_model_dict())
        text, _, _ = text_from_rendered(converter(path))
        return text
