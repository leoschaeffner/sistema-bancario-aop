# banco.py

import logging
from datetime import datetime

# ============================================================
# CONFIGURAÇÃO DO LOG (parte do Aspecto)
# ============================================================

logging.basicConfig(
    level=logging.ERROR,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(),              # mostra no terminal
        logging.FileHandler("banco_erros.log") # salva em arquivo
    ]
)
logger = logging.getLogger("AspectoBancario")


# ============================================================
# PARADIGMA ORIENTADO A ASPECTOS — Verificação de Saldo
# ============================================================

def aspecto_verificar_saldo(funcao_sacar):
    """
    Decorator que intercepta qualquer método 'sacar'.
    Verifica o saldo ANTES de executar o saque.
    Se insuficiente: loga o erro e bloqueia.
    Se suficiente: libera o saque normalmente.
    """
    def wrapper(self, valor):
        if valor > self.saldo:
            # 🔴 ASPECTO AGINDO: interceptou e bloqueou
            logger.error(
                f"[{self.tipo}] Titular: {self.titular} | "
                f"Saldo insuficiente! Saldo: R${self.saldo:.2f} | "
                f"Valor solicitado: R${valor:.2f}"
            )
            print(f" Saldo insuficiente na conta {self.tipo}! "
                  f"Saldo: R${self.saldo:.2f} | Solicitado: R${valor:.2f}")
            return  # bloqueia, não executa o saque
        
        #  Saldo OK — deixa o saque passar
        return funcao_sacar(self, valor)
    
    return wrapper


# ============================================================
# PARADIGMA ORIENTADO A OBJETOS — Estrutura das Contas
# ============================================================

class Conta:
    """Classe base que representa uma conta bancária genérica."""

    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial

    def depositar(self, valor):
        self.saldo += valor
        print(f" Depósito de R${valor:.2f} realizado. Saldo atual: R${self.saldo:.2f}")

    @aspecto_verificar_saldo   # ← O ASPECTO APLICADO AQUI
    def sacar(self, valor):
        self.saldo -= valor
        print(f" Saque de R${valor:.2f} realizado. Saldo atual: R${self.saldo:.2f}")

    def consultar_saldo(self):
        print(f" [{self.tipo}] {self.titular} — Saldo: R${self.saldo:.2f}")


# ============================================================
# AS 4 CONTAS — herdam tudo, incluindo o aspecto automaticamente
# ============================================================

class ContaCorrente(Conta):
    tipo = "Corrente"

class ContaSalario(Conta):
    tipo = "Salário"

class ContaPoupanca(Conta):
    tipo = "Poupança"

class ContaInvestimento(Conta):
    tipo = "Investimento"


# ============================================================
# TESTE — todas as contas sendo verificadas pelo mesmo aspecto
# ============================================================

# ============================================================
# MENU INTERATIVO
# ============================================================

if __name__ == "__main__":

    # Criando as contas do cliente
    cliente = "Leonardo"
    contas = {
        "1": ContaCorrente(titular=cliente, saldo_inicial=500),
        "2": ContaSalario(titular=cliente, saldo_inicial=1200),
        "3": ContaPoupanca(titular=cliente, saldo_inicial=300),
        "4": ContaInvestimento(titular=cliente, saldo_inicial=800),
    }

    while True:
        print("\n" + "=" * 50)
        print("       BANCO AOP — BEM-VINDO, Leonardo!")
        print("=" * 50)
        print("Escolha uma conta:")
        print("  [1] Conta Corrente")
        print("  [2] Conta Salário")
        print("  [3] Conta Poupança")
        print("  [4] Conta Investimento")
        print("  [0] Sair")
        print("-" * 50)

        opcao_conta = input("Conta: ").strip()

        if opcao_conta == "0":
            print("\n👋 Até logo!")
            break

        if opcao_conta not in contas:
            print("❗ Opção inválida!")
            continue

        conta_escolhida = contas[opcao_conta]

        print(f"\n--- Conta {conta_escolhida.tipo} selecionada ---")
        print("  [1] Depositar")
        print("  [2] Sacar")
        print("  [3] Consultar saldo")
        print("  [0] Voltar")

        opcao_acao = input("Ação: ").strip()

        if opcao_acao == "0":
            continue

        elif opcao_acao == "1":
            valor = float(input("Valor para depositar: R$ "))
            conta_escolhida.depositar(valor)

        elif opcao_acao == "2":
            valor = float(input("Valor para sacar: R$ "))
            conta_escolhida.sacar(valor)

        elif opcao_acao == "3":
            conta_escolhida.consultar_saldo()

        else:
            print("❗ Opção inválida!")