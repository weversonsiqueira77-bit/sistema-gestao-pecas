pecas = []
caixas_fechadas = []
caixa_atual = []

CAPACIDADE_CAIXA = 10


def avaliar_peca(peso, cor, comprimento):
    motivos = []

    if peso < 95 or peso > 105:
        motivos.append("Peso fora do padrão (95g a 105g)")

    if cor.lower() not in ["azul", "verde"]:
        motivos.append("Cor inválida (somente azul ou verde)")

    if comprimento < 10 or comprimento > 20:
        motivos.append("Comprimento fora do padrão (10cm a 20cm)")

    if len(motivos) == 0:
        return "Aprovada", []
    else:
        return "Reprovada", motivos


def adicionar_em_caixa(peca):
    global caixa_atual

    caixa_atual.append(peca)

    if len(caixa_atual) == CAPACIDADE_CAIXA:
        caixas_fechadas.append(caixa_atual.copy())
        print("\nCaixa fechada com 10 peças aprovadas.")
        caixa_atual = []


def cadastrar_peca():
    print("\n=== CADASTRAR NOVA PEÇA ===")

    id_peca = input("Digite o ID da peça: ").strip()

    for peca in pecas:
        if peca["id"] == id_peca:
            print("Já existe uma peça cadastrada com esse ID.")
            return

    try:
        peso = float(input("Digite o peso da peça (g): "))
        cor = input("Digite a cor da peça: ").strip()
        comprimento = float(input("Digite o comprimento da peça (cm): "))
    except ValueError:
        print("Erro: peso e comprimento devem ser numéricos.")
        return

    status, motivos = avaliar_peca(peso, cor, comprimento)

    peca = {
        "id": id_peca,
        "peso": peso,
        "cor": cor,
        "comprimento": comprimento,
        "status": status,
        "motivos": motivos
    }

    pecas.append(peca)

    if status == "Aprovada":
        adicionar_em_caixa(peca)

    print(f"Peça {id_peca} cadastrada com sucesso. Status: {status}")


def listar_pecas():
    print("\n=== LISTAGEM DE PEÇAS ===")

    if len(pecas) == 0:
        print("Nenhuma peça cadastrada.")
        return

    for peca in pecas:
        print("-" * 50)
        print(f"ID: {peca['id']}")
        print(f"Peso: {peca['peso']} g")
        print(f"Cor: {peca['cor']}")
        print(f"Comprimento: {peca['comprimento']} cm")
        print(f"Status: {peca['status']}")

        if peca["status"] == "Reprovada":
            print("Motivos da reprovação:")
            for motivo in peca["motivos"]:
                print(f"  - {motivo}")


def remover_peca():
    print("\n=== REMOVER PEÇA CADASTRADA ===")
    id_peca = input("Digite o ID da peça que deseja remover: ").strip()

    for peca in pecas:
        if peca["id"] == id_peca:
            pecas.remove(peca)
            print(f"Peça {id_peca} removida com sucesso.")
            return

    print("Peça não encontrada.")


def listar_caixas_fechadas():
    print("\n=== CAIXAS FECHADAS ===")

    if len(caixas_fechadas) == 0:
        print("Nenhuma caixa foi fechada ainda.")
        return

    for i, caixa in enumerate(caixas_fechadas, start=1):
        print(f"\nCaixa {i} - Total de peças: {len(caixa)}")
        for peca in caixa:
            print(f"  ID da peça: {peca['id']}")


def gerar_relatorio_final():
    print("\n=== RELATÓRIO FINAL ===")

    total_aprovadas = 0
    total_reprovadas = 0
    motivos_reprovacao = {}

    for peca in pecas:
        if peca["status"] == "Aprovada":
            total_aprovadas += 1
        else:
            total_reprovadas += 1
            for motivo in peca["motivos"]:
                if motivo in motivos_reprovacao:
                    motivos_reprovacao[motivo] += 1
                else:
                    motivos_reprovacao[motivo] = 1

    print(f"Total de peças cadastradas: {len(pecas)}")
    print(f"Total de peças aprovadas: {total_aprovadas}")
    print(f"Total de peças reprovadas: {total_reprovadas}")
    print(f"Quantidade de caixas fechadas: {len(caixas_fechadas)}")
    print(f"Peças na caixa atual (ainda não fechada): {len(caixa_atual)}")

    if total_reprovadas > 0:
        print("\nMotivos de reprovação:")
        for motivo, quantidade in motivos_reprovacao.items():
            print(f"- {motivo}: {quantidade} peça(s)")


def exibir_menu():
    print("\n" + "=" * 55)
    print(" SISTEMA DE GESTÃO DE PEÇAS, QUALIDADE E ARMAZENAMENTO ")
    print("=" * 55)
    print("1. Cadastrar nova peça")
    print("2. Listar peças aprovadas/reprovadas")
    print("3. Remover peça cadastrada")
    print("4. Listar caixas fechadas")
    print("5. Gerar relatório final")
    print("0. Sair")


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_peca()
        elif opcao == "2":
            listar_pecas()
        elif opcao == "3":
            remover_peca()
        elif opcao == "4":
            listar_caixas_fechadas()
        elif opcao == "5":
            gerar_relatorio_final()
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
pecas = []
caixas_fechadas = []
caixa_atual = []

CAPACIDADE_CAIXA = 10


def avaliar_peca(peso, cor, comprimento):
    motivos = []

    if peso < 95 or peso > 105:
        motivos.append("Peso fora do padrão (95g a 105g)")

    if cor.lower() not in ["azul", "verde"]:
        motivos.append("Cor inválida (somente azul ou verde)")

    if comprimento < 10 or comprimento > 20:
        motivos.append("Comprimento fora do padrão (10cm a 20cm)")

    if len(motivos) == 0:
        return "Aprovada", []
    else:
        return "Reprovada", motivos


def adicionar_em_caixa(peca):
    global caixa_atual

    caixa_atual.append(peca)

    if len(caixa_atual) == CAPACIDADE_CAIXA:
        caixas_fechadas.append(caixa_atual.copy())
        print("\nCaixa fechada com 10 peças aprovadas.")
        caixa_atual = []


def cadastrar_peca():
    print("\n=== CADASTRAR NOVA PEÇA ===")

    id_peca = input("Digite o ID da peça: ").strip()

    for peca in pecas:
        if peca["id"] == id_peca:
            print("Já existe uma peça cadastrada com esse ID.")
            return

    try:
        peso = float(input("Digite o peso da peça (g): "))
        cor = input("Digite a cor da peça: ").strip()
        comprimento = float(input("Digite o comprimento da peça (cm): "))
    except ValueError:
        print("Erro: peso e comprimento devem ser numéricos.")
        return

    status, motivos = avaliar_peca(peso, cor, comprimento)

    peca = {
        "id": id_peca,
        "peso": peso,
        "cor": cor,
        "comprimento": comprimento,
        "status": status,
        "motivos": motivos
    }

    pecas.append(peca)

    if status == "Aprovada":
        adicionar_em_caixa(peca)

    print(f"Peça {id_peca} cadastrada com sucesso. Status: {status}")


def listar_pecas():
    print("\n=== LISTAGEM DE PEÇAS ===")

    if len(pecas) == 0:
        print("Nenhuma peça cadastrada.")
        return

    for peca in pecas:
        print("-" * 50)
        print(f"ID: {peca['id']}")
        print(f"Peso: {peca['peso']} g")
        print(f"Cor: {peca['cor']}")
        print(f"Comprimento: {peca['comprimento']} cm")
        print(f"Status: {peca['status']}")

        if peca["status"] == "Reprovada":
            print("Motivos da reprovação:")
            for motivo in peca["motivos"]:
                print(f"  - {motivo}")


def remover_peca():
    print("\n=== REMOVER PEÇA CADASTRADA ===")
    id_peca = input("Digite o ID da peça que deseja remover: ").strip()

    for peca in pecas:
        if peca["id"] == id_peca:
            pecas.remove(peca)
            print(f"Peça {id_peca} removida com sucesso.")
            return

    print("Peça não encontrada.")


def listar_caixas_fechadas():
    print("\n=== CAIXAS FECHADAS ===")

    if len(caixas_fechadas) == 0:
        print("Nenhuma caixa foi fechada ainda.")
        return

    for i, caixa in enumerate(caixas_fechadas, start=1):
        print(f"\nCaixa {i} - Total de peças: {len(caixa)}")
        for peca in caixa:
            print(f"  ID da peça: {peca['id']}")


def gerar_relatorio_final():
    print("\n=== RELATÓRIO FINAL ===")

    total_aprovadas = 0
    total_reprovadas = 0
    motivos_reprovacao = {}

    for peca in pecas:
        if peca["status"] == "Aprovada":
            total_aprovadas += 1
        else:
            total_reprovadas += 1
            for motivo in peca["motivos"]:
                if motivo in motivos_reprovacao:
                    motivos_reprovacao[motivo] += 1
                else:
                    motivos_reprovacao[motivo] = 1

    print(f"Total de peças cadastradas: {len(pecas)}")
    print(f"Total de peças aprovadas: {total_aprovadas}")
    print(f"Total de peças reprovadas: {total_reprovadas}")
    print(f"Quantidade de caixas fechadas: {len(caixas_fechadas)}")
    print(f"Peças na caixa atual (ainda não fechada): {len(caixa_atual)}")

    if total_reprovadas > 0:
        print("\nMotivos de reprovação:")
        for motivo, quantidade in motivos_reprovacao.items():
            print(f"- {motivo}: {quantidade} peça(s)")


def exibir_menu():
    print("\n" + "=" * 55)
    print(" SISTEMA DE GESTÃO DE PEÇAS, QUALIDADE E ARMAZENAMENTO ")
    print("=" * 55)
    print("1. Cadastrar nova peça")
    print("2. Listar peças aprovadas/reprovadas")
    print("3. Remover peça cadastrada")
    print("4. Listar caixas fechadas")
    print("5. Gerar relatório final")
    print("0. Sair")


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_peca()
        elif opcao == "2":
            listar_pecas()
        elif opcao == "3":
            remover_peca()
        elif opcao == "4":
            listar_caixas_fechadas()
        elif opcao == "5":
            gerar_relatorio_final()
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()