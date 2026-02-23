🏦 Sistema Bancário com Programação Orientada a Aspectos (AOP)

Desafio de Projeto — Paradigma de Programação Orientado a Aspectos
Desenvolvido em Python 🐍


📋 Sobre o Projeto
Este projeto implementa um sistema bancário combinando dois paradigmas de programação:

Orientado a Objetos (OOP) — estrutura principal das contas bancárias
Orientado a Aspectos (AOP) — verificação de saldo como função transversal (cross-cutting concern)

A ideia central do AOP é separar responsabilidades que se repetem em vários pontos do sistema. Neste caso, a verificação de saldo insuficiente é aplicada automaticamente em todas as contas sem repetir código, usando o conceito de decorators do Python para simular o comportamento de aspectos.

🏗️ Estrutura do Projeto
banco.py               # Código principal
banco_erros.log        # Log gerado automaticamente com os erros de saldo
README.md              # Este arquivo

💡 Como funciona o AOP aqui?
Em Java usaríamos o AspectJ. Em Python, simulamos o mesmo comportamento com decorators:
sacar(valor)
    └── interceptado pelo aspecto
            ├── saldo suficiente?  ✅ → executa o saque
            └── saldo insuficiente? ❌ → loga o erro e bloqueia
O decorator @aspecto_verificar_saldo é aplicado uma única vez na classe base Conta e herdado automaticamente pelas 4 subclasses — sem repetição de código.

🗂️ Contas disponíveis
ContaClasseCorrenteContaCorrenteSalárioContaSalarioPoupançaContaPoupancaInvestimentoContaInvestimento

⚙️ Funcionalidades

✅ Depósito em qualquer conta
✅ Saque com verificação automática de saldo (AOP)
✅ Consulta de saldo
✅ Log de erros com data/hora salvo em arquivo .log
✅ Menu interativo no terminal


🚀 Como executar
Pré-requisito: Python 3.x instalado
bash# Clone o repositório
git clone https://github.com/seu-usuario/sistema-bancario-aop.git

# Entre na pasta
cd sistema-bancario-aop

# Execute
python banco.py

🖥️ Exemplo de uso
==================================================
       BANCO AOP — BEM-VINDO, Leonardo!
==================================================
Escolha uma conta:
  [1] Conta Corrente
  [2] Conta Salário
  [3] Conta Poupança
  [4] Conta Investimento
  [0] Sair
Ao tentar um saque com saldo insuficiente:
❌ Saldo insuficiente na conta Salário! Saldo: R$1200.00 | Solicitado: R$5000.00
Log gerado automaticamente em banco_erros.log:
2026-02-23 12:11:45 [ERROR] [Salário] Titular: Maria | Saldo insuficiente! Saldo: R$1200.00 | Valor solicitado: R$5000.00

🧠 Conceitos aplicados
ConceitoDescriçãoHerançaAs 4 contas herdam da classe base ContaDecoratorFunção que envolve outra para adicionar comportamentoCross-cutting concernVerificação de saldo aplicada a todas as contas via aspectoLoggingRegistro de erros com timestamp em arquivoAOP simuladoParadigma Orientado a Aspectos implementado com recursos nativos do Python

📚 Referências

Programação Orientada a Aspectos — Wikipedia
Decorators em Python — Documentação oficial
AspectJ — Java AOP


👤 Autor
Feito por Leonardo como parte do Desafio de Projeto do curso.