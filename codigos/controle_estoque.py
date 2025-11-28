import json
import uuid
import os
from typing import Dict, List, Optional


ESTOQUE_INICIAL = {
    "estoque": [
        {"codigoProduto": 101, "descricaoProduto": "Caneta Azul", "estoque": 150},
        {"codigoProduto": 102, "descricaoProduto": "Caderno Universitário", "estoque": 75},
        {"codigoProduto": 103, "descricaoProduto": "Borracha Branca", "estoque": 200},
        {"codigoProduto": 104, "descricaoProduto": "Lápis Preto HB", "estoque": 320},
        {"codigoProduto": 105, "descricaoProduto": "Marcador de Texto Amarelo", "estoque": 90},
    ]
}


dados: Dict[str, List[Dict]] = ESTOQUE_INICIAL.copy()
movimentacoes: List[Dict] = []


def buscar_produto(codigo: int) -> Optional[Dict]:
    for produto in dados["estoque"]:
        if produto["codigoProduto"] == codigo:
            return produto
    return None


def gerar_id() -> str:
    """Gera um ID único simplificado."""
    return str(uuid.uuid4())[:8]


def registrar_movimentacao(produto: Dict, tipo: str, qtde: int, descricao: str) -> Dict:
    movimentacao = {
        "id": gerar_id(),
        "produto": produto["descricaoProduto"],
        "codigoProduto": produto["codigoProduto"],
        "tipo": "Entrada" if tipo == "E" else "Saída",
        "quantidade": qtde,
        "descricao": descricao,
        "estoqueFinal": produto["estoque"],
    }
    movimentacoes.append(movimentacao)
    return movimentacao


def salvar_movimentacoes_em_json(caminho_arquivo: str) -> None:
    pasta = os.path.dirname(caminho_arquivo)
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        json.dump(movimentacoes, f, ensure_ascii=False, indent=4)


def realizar_movimentacao() -> None:
    try:
        codigo = int(input("\nDigite o código do produto: "))
    except ValueError:
        print("❌ Código inválido.")
        return

    produto = buscar_produto(codigo)
    if not produto:
        print("❌ Produto não encontrado.")
        return

    print(f"Produto: {produto['descricaoProduto']}")
    print(f"Estoque atual: {produto['estoque']}")

    tipo = input("Digite 'E' para ENTRADA ou 'S' para SAÍDA: ").upper()
    if tipo not in {"E", "S"}:
        print("❌ Tipo inválido!")
        return

    try:
        qtde = int(input("Digite a quantidade: "))
    except ValueError:
        print("❌ Quantidade inválida!")
        return

    if qtde <= 0:
        print("❌ A quantidade deve ser maior que zero.")
        return

    descricao = input("Descrição da movimentação: ")

    if tipo == "S" and qtde > produto["estoque"]:
        print("❌ Estoque insuficiente!")
        return

    if tipo == "E":
        produto["estoque"] += qtde
    else:
        produto["estoque"] -= qtde

    movimentacao = registrar_movimentacao(produto, tipo, qtde, descricao)

    print("\n✅ MOVIMENTAÇÃO REGISTRADA COM SUCESSO!")
    print(f"ID: {movimentacao['id']}")
    print(f"Produto: {movimentacao['produto']}")
    print(f"Tipo: {movimentacao['tipo']}")
    print(f"Quantidade: {movimentacao['quantidade']}")
    print(f"Descrição: {movimentacao['descricao']}")
    print(f"✅ Estoque final: {movimentacao['estoqueFinal']}\n")


def exibir_estoque() -> None:
    print("\n📦 ESTOQUE ATUAL:")
    for p in dados["estoque"]:
        print(f"{p['codigoProduto']} - {p['descricaoProduto']} | Estoque: {p['estoque']}")


def exibir_historico() -> None:
    print("\n📄 HISTÓRICO DE MOVIMENTAÇÕES:")
    if not movimentacoes:
        print("Nenhuma movimentação registrada.")
        return
    for m in movimentacoes:
        print(
            f"{m['id']} - {m['produto']} ({m['tipo']}) "
            f"Qtde: {m['quantidade']} | Estoque final: {m['estoqueFinal']} | {m['descricao']}"
        )


def menu() -> None:
    while True:
        print("\n====== CONTROLE DE ESTOQUE ======")
        print("1 - Nova Movimentação")
        print("2 - Ver Estoque")
        print("3 - Ver Histórico de Movimentações")
        print("4 - Salvar histórico em JSON")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            realizar_movimentacao()
        elif opcao == "2":
            exibir_estoque()
        elif opcao == "3":
            exibir_historico()
        elif opcao == "4":
            salvar_movimentacoes_em_json("resultados/movimentacoes.json")
            print("✅ Histórico salvo em resultados/movimentacoes.json")
        elif opcao == "5":
            print("✅ Sistema finalizado.")
            break
        else:
            print("❌ Opção inválida!")


if __name__ == "__main__":
    menu()
