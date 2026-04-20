from enums import DocumentType

class Document:
    type:DocumentType
    number:str

    def __init__(self, doc_type: DocumentType = None, number: str = ""):
        self.type = doc_type
        self.number = number