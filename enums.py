from enum import Enum

class PersonType(Enum):
    PHYSICAL = 1
    JURIDICAL = 2

    def __str__(self):
        return self.value

class Gender(Enum):
    MALE = "Masculino"
    FEMALE = "Feminino"
    OTHER = "Outro"
    NA = "N/A"

    def __str__(self):
        return self.value

class DocumentType(Enum):
    CPF = "CPF"
    CNPJ = "CNPJ"
    RG = "RG"
    IE = "IE"

class Status(Enum):
    ACTIVE = "Activated"
    DEACTIVE = "Deactivated"