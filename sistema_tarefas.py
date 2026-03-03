lista_tarefas = []

def adicionar_tarefa(id, descricao, data, urgencia="Padrão", status="Pendente"):
    """
    Criação de um dicionário para representar uma tarefa e adicionar na lista global

    Args:
    id (int): Identificador único da tarefa.
    descricao (str): O que deve ser feito.
    data (str): Data de criação ou prazo.
    urgencia (str): Nível de prioridade (padrão: "Padrão")
    status (str): Estado atual da tarefa (padrão: "Pendente")
    """
    nova_tarefa = {
        "id": id,
        "descricao": descricao,
        "data": data,
        "urgencia": urgencia,
        "status": status
    }

    lista_tarefas.append(nova_tarefa)
    print("\n*** NOVA TAREFA CRIADA *** ")
    print(f"ID: {id} | Descrição: {descricao} | Nível de urgência: {urgencia} | Status: {status} | Realizar até: {data}")



def listar_tarefas():
    """
    função para pecorrer a lista de tarefas e mostrar elas na tela para o usuário
    """

    if not lista_tarefas:
        print("[AVISO] - Não há itens na lista")

        while True:
            print("\n[1] - Voltar ao Menu Principal")
            print("[2] - Encerrar Programa")
            escolha = input("O que deseja fazer? >> ")

            if escolha == "1":
                return
            elif escolha == "2":
                print("Encerrando sistema...")
                exit()
            else:
                print("Opção Inválida! Você deve digitar apenas uma das opções disponiveis")
        return

    print("\n\n=== LISTA DE TAREFAS ===")
    for item, tarefa in enumerate(lista_tarefas, start=1):
        print(f"{item} - (ID: {tarefa['id']} | Descrição: {tarefa['descricao']}")
        print(f"    Nível de urgência: {tarefa['urgencia']}")
        print(f"    STATUS ATUAL: {tarefa['status']}")
        print("-" * 40)



def concluir_tarefa(indice):
    """
    Localiza uma tarefa pela posição dela que criamos a partir do numero 1 (indice) para alterar o status
    No sistema começa com 0.

    Args:
    posicao (int): número da tarefa do menu
    """
    posicao = indice - 1
    lista_tarefas[posicao]["status"] = "Concluído"
    print(f"[AÇÃO] - Tarefa {indice} ({lista_tarefas[posicao]['descricao']}) foi atualizada para Concluída!")
    


def remover_tarefa(indice):
    """
    Localiza uma tarefa pela posição dela que criamos a partir do numero 1 (indice) para remover da lista de tarefas
    função semelhante ao de concluir_tarefa

    Args:
    posicao (int): número da tarefa do menu
    """
    posicao = indice - 1
    item_removido = lista_tarefas.pop(posicao)
    print(f"[AÇÃO] - Tarefa {indice} ({item_removido['descricao']}) foi REMOVIDA da lista de tarefas!")



while True:
    print("\n ---------- MENU DE TAREFAS ----------")
    print("Escolha a opção desejada informando o número referente:")
    print("\n[1] - ADICIONAR UMA NOVA TAREFA")
    print("[2] - LISTAR TODAS AS TAREFAS")
    print("[0] - SAIR/CANCELAR")

    opcao = input("O que deseja fazer? >> ")

    if opcao == "1":
        while True:
            id = int(input("Informe o ID: "))
            descricao = input("Descrição da Tarefa: ")
            data = input("Data (DD/MM/AAAA): ")
            urgencia = input("Informe o nível de urgência da tarefa (Pressione Enter para 'Padrão'): ")
            if urgencia.strip() == "":
                adicionar_tarefa(id, descricao, data)
            else:
                adicionar_tarefa(id, descricao, data, urgencia)

            print("\nO que deseja fazer agora?")
            print("\n[1] - Adicionar mais uma tarefa")
            print("[2] - Voltar ao Menu Principal")
            print("[0] - Encerrar Programa")
            acao = input(">> ")

            if acao == "1":
                continue
            elif acao == "2":
                break
            elif acao == "0":
                print("Encerrando sistema...")
                exit()
            else:
                print("Opção Inválida! Retornando ao Menu Principal por segurança")
                break
    elif opcao == "2":
        listar_tarefas()

        if lista_tarefas:
            while True:
                print("\nO que deseja fazer agora?")
                print("\n[1] - Marcar Tarefa como Concluída")
                print("[2] - Remover uma Tarefa")
                print("[3] - Voltar ao Menu Principal")
                print("[0] - Encerrar Programa")
                acao = input(">> ")

                if acao == "1":
                    valor = int(input("Digite o número da tarefa para CONCLUIR: "))
                    concluir_tarefa(valor)
                    listar_tarefas()
                elif acao == "2":
                    valor = int(input("Digite o número da tarefa para REMOVER: "))
                    remover_tarefa(valor)
                    if not lista_tarefas:
                        print("[AVISO] - Não há mais itens na lista")
                        break
                    listar_tarefas()
                elif acao == "3":
                    break
                elif acao == "0":
                    print("Encerrando sistema...")
                    exit()
                else:
                    print("Opção Inválida! Você deve digitar apenas uma das opções disponiveis")
    elif opcao == "0":
        print("Encerrando sistema...")
        break
    else:
        print("Opção Inválida! Você deve digitar apenas uma das opções disponiveis")