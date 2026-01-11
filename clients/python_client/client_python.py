import httpx

BASE_URL = "http://127.0.0.1:8000"


def criar_aluno():
    nome = input("Nome do aluno: ")
    idade = int(input("Idade: "))

    response = httpx.post(
        f"{BASE_URL}/alunos/",
        params={"nome": nome, "idade": idade}
    )

    print("Resposta:", response.json())


def listar_alunos():
    response = httpx.get(f"{BASE_URL}/alunos/")
    print("\nAlunos cadastrados:")
    for aluno in response.json():
        print(aluno)


def listar_treinos_aluno():
    aluno_id = int(input("ID do aluno: "))
    response = httpx.get(f"{BASE_URL}/alunos/{aluno_id}/treinos")
    print("\nTreinos do aluno:")
    for treino in response.json():
        print(treino)


def criar_instrutor():
    nome = input("Nome do instrutor: ")
    especialidade = input("Especialidade: ")

    response = httpx.post(
        f"{BASE_URL}/instrutores/",
        params={"nome": nome, "especialidade": especialidade},
    )

    print("Resposta:", response.json())


def listar_instrutores():
    response = httpx.get(f"{BASE_URL}/instrutores/")
    print("\nInstrutores cadastrados:")
    for instrutor in response.json():
        print(instrutor)


def aluno_cria_treino():
    aluno_id = int(input("ID do aluno: "))
    nome = input("Nome do treino: ")
    descricao = input("Descrição: ")

    response = httpx.post(
        f"{BASE_URL}/treinos/aluno/{aluno_id}",
        params={"nome": nome, "descricao": descricao}
    )

    print("Resposta:", response.json())


def instrutor_cria_treino_para_aluno():
    instrutor_id = int(input("ID do instrutor: "))
    aluno_id = int(input("ID do aluno: "))
    nome = input("Nome do treino: ")
    descricao = input("Descrição: ")

    response = httpx.post(
        f"{BASE_URL}/treinos/instrutor/{instrutor_id}/aluno/{aluno_id}",
        params={"nome": nome, "descricao": descricao}
    )

    print("Resposta:", response.json())


def listar_treinos():
    response = httpx.get(f"{BASE_URL}/treinos/")
    print("\nTodos os treinos:")
    for treino in response.json():
        print(treino)


def menu():
    print("\n=== Cliente Academia ===")
    print("1 - Criar aluno")
    print("2 - Listar alunos")
    print("3 - Listar treinos de um aluno")
    print("4 - Criar instrutor")
    print("5 - Listar instrutores")
    print("6 - Aluno cria treino")
    print("7 - Instrutor cria treino para aluno")
    print("8 - Listar todos os treinos")
    print("0 - Sair")


def main():
    while True:
        menu()
        opcao = input("\nEscolha: ").strip()

        if opcao == "1":
            criar_aluno()
        elif opcao == "2":
            listar_alunos()
        elif opcao == "3":
            listar_treinos_aluno()

        elif opcao == "4":
            criar_instrutor()
        elif opcao == "5":
            listar_instrutores()

        elif opcao == "6":
            aluno_cria_treino()
        elif opcao == "7":
            instrutor_cria_treino_para_aluno()
        elif opcao == "8":
            listar_treinos()

        elif opcao == "0":
            print("Encerrando cliente.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
