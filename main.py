# This is a sample Python script.
# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


#def print_hi(name):
#    name = 'Ronaldo'
#    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.

#if __name__ == '__main__':
#    print_hi('Hello World')

#print("End...")
# See PyCharm help at https://www.jetbrains.com/help/pycharm/



from enums import PersonType, Gender, DocumentType, Status
from datetime import date

from person import Person
from document import Document

def test_physical_person():
    print("Testing Physical Person...")
    p = Person()
    p.type = PersonType.PHYSICAL
    p.name = "Gabriel Torre"
    p.gender = Gender.MALE
    p.birth_date = date(2023, 3, 14)
    p.document1 = Document(DocumentType.CPF, "12345678901")
    p.document2 = Document(DocumentType.RG, "1234567")

    try:
        p.validate()
        print("✅ Physical Person is valid!")
    except ValueError as e:
        print(f"❌ Validation Error: {e}")


def test_legal_person():
    print("\nTesting Juridical Person...")
    c = Person()
    c.type = PersonType.JURIDICAL
    c.name = "Tech Solutions"
    c.company = "Tech Solutions LTDA"
    c.birth_date = date(2010, 1, 1)
    c.document1 = Document(DocumentType.CNPJ, "ABC123456789012")  # Alphanumeric
    c.document2 = Document(DocumentType.IE, "123456789")  # Text

    try:
        c.validate()
        print("✅ Legal Person is valid!")
    except ValueError as e:
        print(f"❌ Validation Error: {e}")


if __name__ == "__main__":
    test_physical_person()
    test_legal_person()