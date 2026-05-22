from pymongo import MongoClient
from dotenv import load_dotenv
import os
from bson import ObjectId

load_dotenv()

# ===== CONEXÃO =====
MONGO_USER = os.getenv("MONGO_USER")
MONGO_PASSWORD = os.getenv("MONGO_PASS")

uri = f"mongodb+srv://{MONGO_USER}:{MONGO_PASSWORD}@cluster0.0xfn5up.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

client = MongoClient(uri)

db = client["crud_usuarios"]
usuarios = db["usuarios"]

client.admin.command("ping")
print("✅ Conectado ao MongoDB\n")


# ===== FUNÇÕES =====
def listar():
    print("\n--- LISTA DE USUÁRIOS ---")
    for u in usuarios.find():
        print(f"ID: {u['_id']} | Nome: {u['nome']} | Email: {u['email']}")


def criar():
    print("\n--- CRIAR USUÁRIO ---")
    nome = input("Nome: ")
    data = input("Data nascimento (YYYY-MM-DD): ")
    email = input("Email: ")
    senha = input("Senha: ")

    usuario = {
        "nome": nome,
        "data_nascimento": data,
        "email": email,
        "senha": senha,
        "ativo": True
    }

    try:
        result = usuarios.insert_one(usuario)
        print(f"Usuário criado com ID: {result.inserted_id}")
    except Exception as e:
        print("Erro:", e)


def atualizar():
    print("\n--- ATUALIZAR USUÁRIO ---")
    id_usuario = input("ID do usuário: ")

    try:
        object_id = ObjectId(id_usuario)
    except:
        print("ID inválido")
        return

    print("Deixe em branco para não alterar")
    nome = input("Novo nome: ")
    data = input("Nova data nascimento: ")
    email = input("Novo email: ")
    senha = input("Nova senha: ")
    ativo = input("Ativo (true/false): ")

    update_data = {}

    if nome:
        update_data["nome"] = nome
    if data:
        update_data["data_nascimento"] = data
    if email:
        update_data["email"] = email
    if senha:
        update_data["senha"] = senha
    if ativo:
        update_data["ativo"] = True if ativo.lower() == "true" else False

    if update_data:
        result = usuarios.update_one(
            {"_id": object_id},
            {"$set": update_data}
        )
        print(f"Atualizados: {result.modified_count}")
    else:
        print("Nada para atualizar")

def deletar():
    print("\n--- DELETAR USUÁRIO ---")
    id_usuario = input("ID do usuário: ")

    try:
        object_id = ObjectId(id_usuario)
    except:
        print("ID inválido")
        return

    result = usuarios.delete_one({"_id": object_id})
    print(f"Deletados: {result.deleted_count}")


# ===== MENU =====
while True:
    print("\n========= MENU =========")
    print("0 - Terminar")
    print("1 - Listar usuários")
    print("2 - Criar usuário")
    print("3 - Atualizar usuário")
    print("4 - Deletar usuário")

    opcao = input("Escolha: ")

    if opcao == "0":
        print("\nEncerrando...")
        break
    elif opcao == "1":
        listar()
    elif opcao == "2":
        criar()
    elif opcao == "3":
        atualizar()
    elif opcao == "4":
        deletar()
    else:
        print("Opção inválida")