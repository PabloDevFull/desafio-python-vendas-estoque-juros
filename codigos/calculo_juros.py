from datetime import datetime
from typing import Tuple


MULTA_POR_DIA = 0.025  # 2,5% ao dia


def parse_data(data_str: str) -> datetime.date:
    """Converte string dd/mm/aaaa em date, levantando erro se inválida."""
    try:
        return datetime.strptime(data_str, "%d/%m/%Y").date()
    except ValueError as exc:
        raise ValueError("Data inválida. Use o formato dd/mm/aaaa.") from exc


def calcular_juros(valor: float, data_vencimento: str) -> Tuple[float, float, int]:
    """Retorna (juros, total, dias_atraso)."""
    hoje = datetime.now().date()
    vencimento = parse_data(data_vencimento)

    if hoje <= vencimento:
        return 0.0, valor, 0

    dias_atraso = (hoje - vencimento).days
    juros = valor * MULTA_POR_DIA * dias_atraso
    total = valor + juros
    return juros, total, dias_atraso


def executar_calculo() -> None:
    try:
        valor = float(input("Digite o valor da conta: R$ "))
        if valor <= 0:
            print("❌ O valor deve ser maior que zero.")
            return
    except ValueError:
        print("❌ Valor inválido.")
        return

    data_vencimento = input("Digite a data de vencimento (dd/mm/aaaa): ")

    try:
        juros, total, dias_atraso = calcular_juros(valor, data_vencimento)
    except ValueError as e:
        print(f"❌ {e}")
        return

    hoje = datetime.now().date()
    vencimento = parse_data(data_vencimento)

    print(f"\n📅 Data de vencimento: {vencimento.strftime('%d/%m/%Y')}")
    print(f"📅 Data de hoje: {hoje.strftime('%d/%m/%Y')}")

    if dias_atraso == 0:
        print("✅ Pagamento em dia. Nenhum juros aplicado.")
        print(f"Valor a pagar: R$ {total:.2f}")
    else:
        print(f"⏱ Dias em atraso: {dias_atraso} dias")
        print(f"💰 Juros (2,5% ao dia): R$ {juros:.2f}")
        print(f"✅ Valor total a pagar: R$ {total:.2f}")


if __name__ == "__main__":
    executar_calculo()
