# Auditoria de rede doméstica em Python — v1
# Projeto do plano de estudos (terceiro projeto do portfólio).
# v1: lê uma configuração de exemplo em CSV e compara cada item
# com o valor seguro esperado, mostrando PASS, ATENÇÃO ou RISCO.
# Só usa configuração de exemplo (fictícia). Nunca senhas reais,
# credenciais do roteador ou dados da rede de verdade.

import csv

ARQUIVO = "rede-exemplo.csv"

# Itens que, quando fora do esperado, são RISCO (e não só ATENÇÃO).
ITENS_RISCO = {"criptografia_wifi", "senha_admin", "administracao_remota", "wps"}


def valores_esperados(esperado):
    # O campo "esperado" pode ter mais de uma opção, ex.: "WPA2 ou WPA3".
    # Aqui a gente separa as opções e deixa tudo em minúsculo.
    partes = esperado.replace(" ou ", "/").split("/")
    return [parte.strip().lower() for parte in partes]


def avaliar(item, valor, esperado):
    if valor.strip().lower() in valores_esperados(esperado):
        return "PASS"
    if item.strip().lower() in ITENS_RISCO:
        return "RISCO"
    return "ATENÇÃO"


def main():
    print("=== Auditoria de rede doméstica — v1 ===")
    print(f"Lendo: {ARQUIVO}\n")

    total = 0
    total_pass = 0
    total_atencao = 0
    total_risco = 0

    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            item = linha["item"].strip()
            valor = linha["valor"].strip()
            esperado = linha["esperado"].strip()
            resultado = avaliar(item, valor, esperado)

            total += 1
            if resultado == "PASS":
                total_pass += 1
            elif resultado == "ATENÇÃO":
                total_atencao += 1
            else:
                total_risco += 1

            print(f"[{resultado}] {item}: {valor} (esperado: {esperado})")

    print(f"\nTotal de itens verificados: {total}")
    print(f"PASS: {total_pass}")
    print(f"ATENÇÃO: {total_atencao}")
    print(f"RISCO: {total_risco}")

    if total_risco > 0:
        print("\nHá itens de RISCO: corrija esses primeiro.")


if __name__ == "__main__":
    main()
