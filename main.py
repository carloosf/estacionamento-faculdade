import os
from controle import ControleEstacionamento


def limpar_console():
    os.system("cls" if os.name == "nt" else "clear")


def exibir_cabecalho(titulo):
    print()
    print("┌" + "─" * 53 + "┐")
    print("│" + f"  {titulo:^49}" + "  │")
    print("└" + "─" * 53 + "┘")


def menu_principal():
    exibir_cabecalho("SISTEMA DE ESTACIONAMENTO")
    print("  ┌──────┬───────────────────────────────────────┐")
    print("  │   1  │ Cadastrar automovel                   │")
    print("  │   2  │ Registrar entrada                     │")
    print("  │   3  │ Registrar saida                       │")
    print("  │   4  │ Automoveis estacionados               │")
    print("  │   5  │ Historico de registros                │")
    print("  │   6  │ Consultar boxes                       │")
    print("  │   0  │ Encerrar                              │")
    print("  └──────┴───────────────────────────────────────┘")
    return input("\n  Opcao: ").strip()


def opcao_cadastrar(ctrl):
    exibir_cabecalho("CADASTRAR AUTOMOVEL")
    placa = input("  Placa...........: ").strip()
    descricao = input("  Descricao/Modelo: ").strip()
    cor = input("  Cor.............: ").strip()

    if not placa or not descricao or not cor:
        print("\n  ERRO: Preencha todos os campos.")
        return

    print("\n  Categoria: [1] Sedan  [2] Motocicleta  [3] Picape")
    op = input("  Escolha.........: ").strip()
    categorias = {"1": "sedan", "2": "motocicleta", "3": "picape"}
    categoria = categorias.get(op)

    if categoria is None:
        print("\n  ERRO: Categoria invalida.")
        return

    try:
        automovel = ctrl.cadastrar_automovel(placa, descricao, cor, categoria)
        print(f"\n  OK! {automovel}")
    except ValueError as e:
        print(f"\n  ERRO: {e}")


def opcao_entrada(ctrl):
    exibir_cabecalho("REGISTRAR ENTRADA")
    placa = input("  Placa do automovel: ").strip()
    if not placa:
        print("\n  ERRO: Informe a placa.")
        return

    boxes = ctrl.consultar_boxes()
    disponiveis = [b for b in boxes if not b["status"]]
    if not disponiveis:
        print("\n  ERRO: Estacionamento lotado.")
        return

    print(
        "\n  Boxes livres: "
        + ", ".join(str(b["numero"]) for b in disponiveis)
    )

    try:
        numero = int(input("  Numero do box.....: ").strip())
    except ValueError:
        print("\n  ERRO: Numero invalido.")
        return

    try:
        momento = ctrl.registrar_entrada(placa, numero)
        print(f"\n  OK! Entrada: {momento}")
    except ValueError as e:
        print(f"\n  ERRO: {e}")


def opcao_saida(ctrl):
    exibir_cabecalho("REGISTRAR SAIDA")
    placa = input("  Placa do automovel: ").strip()
    if not placa:
        print("\n  ERRO: Informe a placa.")
        return

    try:
        momento, total, categoria = ctrl.registrar_saida(placa)
        print(f"\n  OK! Saida: {momento}")
        print(f"  Categoria.......: {categoria}")
        print(f"  Valor a pagar...: R$ {total:.2f}")
    except ValueError as e:
        print(f"\n  ERRO: {e}")


def opcao_estacionados(ctrl):
    exibir_cabecalho("AUTOMOVEIS ESTACIONADOS")
    lista = ctrl.listar_estacionados()

    if not lista:
        print("  Nenhum automovel estacionado no momento.")
        return

    print(
        f"  {'Placa':<10} {'Descricao':<18} {'Cor':<10} "
        f"{'Categoria':<13} {'Box':<5} {'Entrada'}"
    )
    print("  " + "─" * 78)
    for item in lista:
        print(
            f"  {item['placa']:<10} {item['descricao']:<18} "
            f"{item['cor']:<10} {item['categoria']:<13} "
            f"{item['numero']:<5} {item['entrada']}"
        )


def opcao_historico(ctrl):
    exibir_cabecalho("HISTORICO DE REGISTROS")
    lista = ctrl.historico()

    if not lista:
        print("  Nenhum registro encontrado.")
        return

    print(
        f"  {'Placa':<10} {'Descricao':<18} {'Categoria':<13} "
        f"{'Box':<5} {'Entrada':<20} {'Saida':<20} {'Valor'}"
    )
    print("  " + "─" * 105)
    for item in lista:
        s = item["saida"] if item["saida"] else "Estacionado"
        v = f"R$ {item['total_pago']:.2f}" if item["total_pago"] else "-"
        print(
            f"  {item['placa']:<10} {item['descricao']:<18} "
            f"{item['categoria']:<13} {item['numero']:<5} "
            f"{item['entrada']:<20} {s:<20} {v}"
        )


def opcao_boxes(ctrl):
    exibir_cabecalho("CONSULTAR BOXES")
    boxes = ctrl.consultar_boxes()

    print(f"  {'Numero':<10} {'Situacao'}")
    print("  " + "─" * 22)
    for b in boxes:
        s = "OCUPADO" if b["status"] else "LIVRE"
        print(f"  {b['numero']:<10} {s}")

    livres = sum(1 for b in boxes if not b["status"])
    ocupados = sum(1 for b in boxes if b["status"])
    print(f"\n  Resumo: {livres} livre(s) | {ocupados} ocupado(s)")


def executar():
    limpar_console()
    ctrl = ControleEstacionamento()

    rotas = {
        "1": opcao_cadastrar,
        "2": opcao_entrada,
        "3": opcao_saida,
        "4": opcao_estacionados,
        "5": opcao_historico,
        "6": opcao_boxes,
    }

    while True:
        op = menu_principal()

        if op == "0":
            print("\n  Sistema encerrado.\n")
            break

        acao = rotas.get(op)
        if acao:
            acao(ctrl)
        else:
            print("\n  ERRO: Opcao invalida.")

        input("\n  Tecle Enter para continuar...")
        limpar_console()


if __name__ == "__main__":
    executar()
