# Person Registration System

Este projeto é um sistema de cadastro de pessoas desenvolvido em **Python**, utilizando os princípios de **Programação Orientada a Objetos (POO)**. O sistema suporta dois tipos de registros (Pessoa Física e Pessoa Jurídica) com regras de validação rigorosas e tipos de dados estruturados através de Enums e Composição.

## 🚀 Funcionalidades

- **Cadastro Híbrido**: Suporte para `Physical Person` (Tipo 1) e `Legal Person` (Tipo 2).
- **Gerenciamento de Documentos**: Classe dedicada para documentos, permitindo diferentes tipos (CPF, CNPJ, RG, IE).
- **Validação Automática**: Métodos internos que verificam obrigatoriedade, tipos de dados e limites de caracteres.
- **Rastreamento de Tempo**: Registro automático de data de criação e atualização.

## 🛠️ Arquitetura do Projeto

O projeto está organizado em três módulos principais para facilitar a manutenção:

1.  **`enums`**: Contém todas as enumerações (Gênero, Status, Tipo de Pessoa, Tipo de Documento).
2.  **`models`**: Contém as classes `Person` e `Document` com a lógica de negócio e validações.
3.  **`main`**: Script de execução e testes das classes.

## 📋 Regras de Negócio e Validação

### 1. Pessoa Física (Physical Person)
- **Tipo**: Deve ser `PHYSICAL`.
- **Nome**: Obrigatório (Máx. 100 caracteres).
- **Gênero**: Obrigatório (Masculino, Feminino ou N/A).
- **Data de Nascimento**: Obrigatória (Tipo `date`).
- **Documento 1 (CPF)**: Obrigatório, máximo 11 caracteres, apenas números.
- **Documento 2 (RG)**: Obrigatório, máximo 8 caracteres, apenas números.

### 2. Pessoa Jurídica (Legal Person)
- **Tipo**: Deve ser `LEGAL`.
- **Nome & Company**: Obrigatórios (Máx. 100 caracteres cada).
- **Data de Fundação**: Obrigatória (usando o campo `birth_date`).
- **Documento 1 (CNPJ)**: Obrigatório, máximo 15 caracteres, permite alfanumérico.
- **Documento 2 (IE)**: Obrigatório, formato livre (texto).

## 💻 Como Usar

```python
from models import Person, Document
from enums import PersonType, Gender, DocumentType
from datetime import date

# Instanciando uma nova pessoa
p = Person()
p.type = PersonType.PHYSICAL
p.name = "Nome do Usuário"
p.birth_date = date(1990, 1, 1)
p.document1 = Document(DocumentType.CPF, "12345678901")

# Validando os dados
try:
    p.validate()
    print("Cadastro válido!")
except ValueError as e:
    print(f"Erro de validação: {e}")
```
---

🔧 Requisitos

    Python 3.8+

    Módulo nativo datetime e enum

Desenvolvido como exemplo de boas práticas em Python OOP.

Autor: <br>
Ronaldo César Torre <br>
Software Engineer
