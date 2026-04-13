import json
import os

contas = "contas.json"

if os.path.exists(contas):
    with open(contas, "r") as f:
        dados = json.load(f)
        excelente = dados["excelente"]
        ruim = dados["ruim"]
else:
    excelente = 0
    ruim = 0

while True:
    
    nome_usuario = input("Informe o seu nome: ")
    idade_usuario = int(input("Informe a sua idade: "))
    
    while True:
        try:  
            classificacao = int(input("Como você classificaria o atendimento prestado, entre excelente (1), bom (2) ou ruim (3)? "))
            break
        except ValueError:  
            print("Por favor, digite um número: 1, 2 ou 3.")

    if classificacao == 1:
        print("Obrigado pela sua avaliação positiva!")
        excelente += 1

    elif classificacao == 2:
        print("Agradecemos a sua avaliação e esperamos melhorar ainda mais!")

    elif classificacao == 3:
        print("Lamentamos que sua experiência não tenha sido satisfatória. Estamos trabalhando para melhorar nossos serviços.")
        ruim += 1

    else:  
        print("Classificação inválida. Por favor, informe '1', '2' ou '3'.")
        

    print(f"Número de avaliações excelentes: {excelente}")
    print(f"Número de avaliações ruins: {ruim}")
    
    continuar = input("Deseja continuar coletando avaliações? (s/n): ").lower()
    if continuar != 's':
        break

print(f"Total de avaliações excelentes: {excelente}")
print(f"Total de avaliações ruins: {ruim}")

with open(contas, "w") as f:
    json.dump({"excelente": excelente, "ruim": ruim}, f)