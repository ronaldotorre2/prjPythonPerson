from datetime import date, datetime

from document import Document
from enums import PersonType, Gender, DocumentType, Status

class Person:
    type: PersonType
    name: str
    company: str
    gender:Gender
    birthdate: date
    age: int
    document1: Document
    document2: Document
    status: Status
    createdAt: datetime
    updatedAt: datetime


    def __init__(self):
        self.type: PersonType = None
        self.name = ""
        self.company = ""
        self.age = 0
        self.birth_date: date = None
        self.document1: Document = Document()
        self.document2: Document = Document()
        self.status: Status = Status.ACTIVE
        self.createdAt: datetime = datetime.now()

    def validate(self):
        """Main validation entry point."""
        if not self.type:
            raise ValueError("Person type (PHYSICAL or JURIDICAL) is mandatory.")

        if self.type == PersonType.PHYSICAL:
            self._validate_physical()
        elif self.type == PersonType.JURIDICAL:
            self._validate_legal()

        # Common validation
        if not self.status:
            raise ValueError("Status is mandatory.")

    def _validate_physical(self):
        # Name: Required, max 100
        if not self.name or len(self.name) > 100:
            raise ValueError("Name is mandatory and must be up to 100 characters.")

        # Gender: Mandatory (Must not be N/A depending on strictness, but here follows enum)
        if not isinstance(self.gender, Gender):
            raise ValueError("Invalid gender.")

        # Birth Date: Mandatory
        if not isinstance(self.birth_date, date):
            raise ValueError("Birth date is mandatory for physical persons.")

        # Document 1: Must be CPF, only numbers, max 11
        if self.document1.type != DocumentType.CPF:
            raise ValueError("Document 1 must be CPF for physical persons.")
        if not self.document1.number.isdigit() or len(self.document1.number) > 11:
            raise ValueError("CPF must contain only numbers and have a maximum of 11 digits.")

        # Document 2: Must be RG, only numbers, max 8
        if self.document2.type != DocumentType.RG:
            raise ValueError("Document 2 must be RG for physical persons.")
        if not self.document2.number.isdigit() or len(self.document2.number) > 8:
            raise ValueError("RG must contain only numbers and have a maximum of 8 digits.")

    def _validate_legal(self):
        # Name & Company: Required, max 100
        if not self.name or len(self.name) > 100:
            raise ValueError("Name is mandatory for legal persons (max 100).")
        if not self.company or len(self.company) > 100:
            raise ValueError("Company name is mandatory (max 100).")

        # Birth Date (Foundation): Mandatory
        if not isinstance(self.birth_date, date):
            raise ValueError("Foundation date (birth_date) is mandatory.")

        # Document 1: Must be CNPJ, alphanumeric, max 15
        if self.document1.type != DocumentType.CNPJ:
            raise ValueError("Document 1 must be CNPJ for legal persons.")
        if len(self.document1.number) > 15:
            raise ValueError("CNPJ must have a maximum of 15 characters.")

        # Document 2: Must be IE, text
        if self.document2.type != DocumentType.IE:
            raise ValueError("Document 2 must be IE for legal persons.")
        if not self.document2.number:
            raise ValueError("IE number is mandatory.")
