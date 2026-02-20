from banco import Banco
from transacao import Transacao

# Criando banco
meu_banco = Banco("Nubank".upper(), "002")

# Criando transação
minha_transacao = Transacao(-20, "PIX")

# Exibindo informações
print(meu_banco.nome)
print(minha_transacao.valor)
