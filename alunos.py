from typing import List, Optional
import itertools

# ---------------------------
# CLASSES
# ---------------------------

class Address:
    def __init__(self, rua: str, cidade: str, cep: str):
        self.rua = rua
        self.cidade = cidade
        self.cep = cep

    def __str__(self): ## Metodo ToString() do java
        return f"{self.rua}, {self.cidade} - {self.cep}"

class Student:
    _id_iter = itertools.count(1)  # gera IDs auto-incrementais, biblioteca itertools

    def __init__(self, nome: str, idade: int, email: str, address: Optional[Address] = None):
        self.id = next(Student._id_iter) # next é uma função do Python que pega o próximo valor de um iterador.
        self.nome = nome
        self.idade = idade
        self.email = email
        self._address = address  # exemplo de atributo "encapsulado" por convenção

    def to_dict(self): # Metódo para transformar em um dicionário, para exibir bonitinho
        return {
            "id": self.id,
            "nome": self.nome,
            "idade": self.idade,
            "email": self.email,
            "address": str(self._address) if self._address else None # verifica se se o aluno tem endereço (self._address).
        }

    def __str__(self):
        addr = str(self._address) if self._address else "—"
        return f"[{self.id}] {self.nome} | {self.idade} anos | {self.email} | {addr}"
# ---------------------------
# ENCAPSULAMENTO COM PROPERTY
# ---------------------------

    @property
    def address(self): 
        return self._address

    @address.setter
    def address(self, value: Address):
        self._address = value

# ---------------------------
# HERANCA E POLIMORFISMO
# ---------------------------

class ScholarStudent(Student):
    def __init__(self, nome: str, idade: int, email: str, scholarship_percent: float):
        super().__init__(nome, idade, email)
        self.scholarship_percent = scholarship_percent

    def __str__(self):
        base = super().__str__() # guardando a string retornada pelo método da classe pai
        return f"{base} | Bolsa: {self.scholarship_percent}%"

# ---------------------------
# REPOSITORIO 
# ---------------------------

students: List[Student] = []

def add_student(student: Student):
    students.append(student)

def list_students():
    if not students:
        print("Nenhum aluno cadastrado.")
        return
    for student in students:
        print(student)

def find_student_by_id(student_id: int) -> Optional[Student]:
    for student in students:
        if student.id == student_id:
            return student
    return None

def update_student(student_id: int, nome: Optional[str] = None, idade: Optional[int] = None, email: Optional[str] = None):
    student = find_student_by_id(student_id)
    if not student:
        print("Aluno não encontrado.")
        return False
    if nome:
        student.nome = nome
    if idade:
        student.idade = idade
    if email:
        student.email = email
    return True

def remove_student(student_id: int):
    student = find_student_by_id(student_id)
    if not students:
        print("Aluno não encontrado.")
        return False
    students.remove(student)
    return True

# ---------------------------
#MENU
# ---------------------------

def input_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Digite um número válido.")

def menu():
    while True:
        print("\n=== CADASTRO DE ALUNOS ===")
        print("1 - Adicionar aluno")
        print("2 - Listar alunos")
        print("3 - Atualizar aluno")
        print("4 - Remover aluno")
        print("5 - Buscar aluno por ID")
        print("6 - Adicionar aluno com bolsa (exemplo herança)")
        print("0 - Sair")
        opc = input("Escolha a opção: ").strip()

        if opc == "1":
            nome = input("Nome: ").strip()
            idade = input_int("Idade: ")
            email = input("Email: ").strip()
            quer_endereco = input("Deseja adicionar endereço? (s/n): ").strip().lower() == "s"
            address = None
            if quer_endereco:
                rua = input("Rua: ").strip()
                cidade = input("Cidade: ").strip()
                cep = input("CEP: ").strip()
                address = Address(rua, cidade, cep)
            aluno = Student(nome, idade, email, address)
            add_student(aluno)
            print("✅ Aluno cadastrado:", aluno)

        elif opc == "2":
            print("\n--- Lista de alunos ---")
            list_students()

        elif opc == "3":
            id_upd = input_int("ID do aluno a atualizar: ")
            s = find_student_by_id(id_upd)
            if not s:
                print("Aluno não encontrado.")
                continue
            print("Deixe em branco para não alterar.")
            novo_nome = input(f"Nome ({s.nome}): ").strip()
            nova_idade = input(f"Idade ({s.idade}): ").strip()
            novo_email = input(f"Email ({s.email}): ").strip()
            update_student(
                id_upd,
                nome=novo_nome or None,
                idade=int(nova_idade) if nova_idade else None,
                email=novo_email or None
            )
            print("✅ Aluno atualizado:", find_student_by_id(id_upd))

        elif opc == "4":
            id_rem = input_int("ID do aluno a remover: ")
            ok = remove_student(id_rem)
            if ok:
                print("✅ Removido com sucesso.")
            else:
                print("Nada foi removido.")

        elif opc == "5":
            id_busca = input_int("ID do aluno a buscar: ")
            s = find_student_by_id(id_busca)
            if s:
                print("Aluno encontrado:", s)
            else:
                print("Aluno não encontrado.")

        elif opc == "6":
            nome = input("Nome: ").strip()
            idade = input_int("Idade: ")
            email = input("Email: ").strip()
            bolsa = float(input("Percentual de bolsa (ex: 50): "))
            aluno = ScholarStudent(nome, idade, email, scholarship_percent=bolsa)
            add_student(aluno)
            print("✅ Aluno com bolsa cadastrado:", aluno)

        elif opc == "0":
            print("Saindo... até mais.")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()
