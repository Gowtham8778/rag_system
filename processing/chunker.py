from langchain_text_splitters import MarkdownHeaderTextSplitter


class DocumentChunker:
    def __init__(self):
        self.splitter = MarkdownHeaderTextSplitter(
            headers_to_split_on=[
                ("#", "section"),
                ("##", "subsection"),
            ]
        )

    def split(self, text: str):
        return self.splitter.split_text(text)
