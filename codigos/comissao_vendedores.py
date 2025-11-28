import json
import os
from typing import Dict, List


dados = {
    "vendas": [
        {"vendedor": "João Silva", "valor": 1200.50},
        {"vendedor": "João Silva", "valor": 950.75},
        {"vendedor": "João Silva", "valor": 1800.00},
        {"vendedor": "João Silva", "valor": 1400.30},
        {"vendedor": "João Silva", "valor": 1100.90},
        {"vendedor": "João Silva", "valor": 1550.00},
        {"vendedor": "João Silva", "valor": 1700.80},
        {"vendedor": "João Silva", "valor": 250.30},
        {"vendedor": "João Silva", "valor": 480.75},

        {"vendedor": "Maria Souza", "valor": 2100.40},
        {"vendedor": "Maria Souza", "valor": 1350.60},
        {"vendedor": "Maria Souza", "valor": 950.20},
        {"vendedor": "Maria Souza", "valor": 1600.75},
        {"vendedor": "Maria Souza", "valor": 1750.00},
        {"vendedor": "Maria Souza", "valor": 1450.90},
        {"vendedor": "Maria Souza", "valor": 400.50},
        {"vendedor": "Maria Souza", "valor": 180.20},
        {"vendedor": "Maria Souza", "valor": 90.75},

        {"vendedor": "Carlos Oliveira", "valor": 800.50},
        {"vendedor": "Carlos Oliveira", "valor": 1200.00},
        {"vendedor": "Carlos Oliveira", "valor": 1950.30},
        {"vendedor": "Carlos Oliveira", "valor": 1750.80},
        {"vendedor": "Carlos Oliveira", "valor": 1300.60},
        {"vendedor": "Carlos Oliveira", "valor": 300.40},
        {"vendedor": "Carlos Oliveira", "valor": 500.00},
        {"vendedor": "Carlos Oliveira", "valor": 125.75},

        {"vendedor": "Ana Lima", "valor": 1000.00},
        {"vendedor": "Ana Lima", "valor": 1100.50},
        {"vendedor": "Ana Lima", "valor": 1250.75},
        {"vendedor": "Ana Lima", "valor": 1400.20},
        {"vendedor": "Ana Lima", "valor": 1550.90},
        {"vendedor": "Ana Lima", "valor": 1650.00},
        {"vendedor": "Ana Lima", "valor": 75.30},
        {"vendedor": "Ana Lima", "valor": 420.90},
        {"vendedor": "Ana Lima", "valor": 315.40},
    ]
}


def calcular_comissao(valor: float) -> float:
    """Calcula a comissão de uma venda de acordo com a faixa de valor."""
    if valor < 100:
        return 0.0
    if valor < 500:
        return valor * 0.01
    return valor * 0.05


def calcular_comissoes_por_vendedor(dados_vendas: Dict) -> Dict[str, float]:
    """Retorna um dicionário com a comissão total por vendedor."""
    comissoes: Dict[str, float] = {}

    for venda in dados_vendas.get("vendas", []):
        vendedor = venda["vendedor"]
        valor = venda["valor"]
        comissao = calcular_comissao(valor)
        comissoes[vendedor] = comissoes.get(vendedor, 0.0) + comissao

    return comissoes


def salvar_comissoes_em_json(comissoes: Dict[str, float], caminho_arquivo: str) -> None:
    """Salva as comissões em um arquivo JSON, garantindo que a pasta exista."""
    pasta = os.path.dirname(caminho_arquivo)
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        json.dump(comissoes, f, ensure_ascii=False, indent=4)


def exibir_comissoes(comissoes: Dict[str, float]) -> None:
    """Exibe as comissões formatadas no console."""
    print("COMISSÃO TOTAL POR VENDEDOR:\n")
    for vendedor, total in sorted(comissoes.items()):
        print(f"{vendedor}: R$ {total:.2f}")


if __name__ == "__main__":
    comissoes_calculadas = calcular_comissoes_por_vendedor(dados)
    exibir_comissoes(comissoes_calculadas)
    salvar_comissoes_em_json(comissoes_calculadas, "resultados/comissoes.json")
    print("\n✅ Arquivo salvo em: resultados/comissoes.json")
