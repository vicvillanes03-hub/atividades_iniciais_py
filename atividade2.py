nome = input("Digite seu nome: ")
cpf = int(input("Digite seu CPF: "))
cliente = input("Digite o tipo de cliente (PREMIUM, GOLD ou REGULAR): ")
peso = float(input("Digite o peso da bagagem despachada: "))

if cliente == "premium":
    limite = 40
    if peso <= 40:
        print("Atenção", nome, "você não excedeu o limite de peso do cliente", cliente,)
    else:
        excesso = peso - limite
        valor = excesso * 2
        print("Atenção", nome, "você excedeu o limite de", peso, "em",excesso, )
        print("Será necessário pagar R$", valor, "no balcão")

elif cliente == "gold":
    limite = 30
    if peso <= 30:
        print("Atenção", nome, "você não excedeu o limite de peso do cliente", cliente,)
    else:
        excesso = peso - limite
        valor = excesso * 2
        print("Atenção", nome, "você excedeu o limite de", peso, "em",excesso, )
        print("Será necessário pagar R$", valor, "no balcão")

elif cliente == "regular":
    limite = 20
    if peso <= 20:
        print("Atenção", nome, "você não excedeu o limite de peso do cliente", cliente,)
    else:
        excesso = peso - limite
        valor = excesso * 2
        print("Atenção", nome, "você excedeu o limite de", peso, "em",excesso, )
        print("Será necessário pagar R$", valor, "no balcão")