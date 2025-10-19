tarefas = []

while True:
    print("\n==== LISTA DE TAREFAS ====")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a tarefa: ")
        tarefas.append(tarefa)
        print("✅ Tarefa adicionada com sucesso!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("📭 Nenhuma tarefa na lista.")
        else:
            print("\n📋 Suas tarefas:")
            for i, tarefa in enumerate(tarefas, start=1):
                print(f"{i}. {tarefa}")

    elif opcao == "3":
        if len(tarefas) == 0:
            print("📭 Nenhuma tarefa para remover.")
        else:
            for i, tarefa in enumerate(tarefas, start=1):
                print(f"{i}. {tarefa}")
            indice = int(input("Digite o número da tarefa que deseja remover: ")) - 1
            if 0 <= indice < len(tarefas):
                removida = tarefas.pop(indice)
                print(f"❌ Tarefa removida: {removida}")
            else:
                print("⚠️ Número inválido!")

    elif opcao == "4":
        print("👋 Saindo... até mais!")
        break

    else:
        print("❌ Opção inválida. Tente novamente.")
