#Crie um programa onde o preço do pão será guardado em uma variavel. após isso, o usuario digitara quanto de dinheiro ele tem. Caso ele tenha dinheiro suficiente, uma mensagem será exibida informando que ele comprou o pão. do contrario, coloque dinheiro insuficiente

# Desmontando {total:.2f}SignificadoExemplo{total}
# Pega o valor da variável totalSe total = 3.5:Diz "agora vou formatar".
# 2Mostra só 2 casas decimais3.50f"f" de float = número decimalEntão f"Total: R$ {total:.2f}" com total = 3.5 vira → Total: R$ 3.503. Pra que s

print("Bom dia")
print("Bem vindo a padaria Pão Doce")
print("Valores dos pães")
print("tradicional 1 real")
preco_pao = 1.0
qtd_paes = int(input("Quantos pães tradicionais o senhor(a) deseja? "))
dinheiro = float(input("Quanto de dinheiro o senhor(a) tem? R$ "))

total = qtd_paes * preco_pao
print(f"Total a pagar: R$ {total:.2f}")

if dinheiro >= total:
    troco = dinheiro - total
    print("Você tem direito a comprar os nossos pães!")
    print(f"Seu troco: R$ {troco:.2f}")
else:
    falta = total - dinheiro
print(f"Dinheiro insuficiente. Faltam R$ {falta:.2f}")
pao_tradicional = int(1)
print("Quanto de pão tradicional o senhor(a) deseja? ")
int(input("Quanto de dinheiro o senhor(a) tem ?"))
resultado = 1 > 0
if pao_tradicional >= 1:
    print("Você tem direito a comprar os nossos pães")

