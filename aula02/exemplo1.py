#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#salario = 3000
#bonus = 300
#total = salario + bonus 

#print(f'O total do salário desse mês com o bonûs foi de {total} reais')

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Exemplo de Entrada Valores pelo usuário:
#nome = input('informe o nome:')
#print(f'Olá {nome} !')
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#salario = float(input('Qual é o seu salário:'))

#bonus = float(input("Qual é seu bônus: "))

#total_salario = salario + bonus

#print(f'Finalmente eu posso ver que o total foi {total_salario} reais .')

# string = texto
# float = Números decimais 
# int = Número inteiro
# bool = True or False

# Cálculo de Porcentagem:
preco = float(input('Qual seu preço: '))
quantidade = int(input('Qual a Quantidade: '))
total = preco * quantidade
desconto = total * 0.1
valor_desconto = total - desconto 
print(f'Valor a pagar : { valor_desconto}')
print(f'O valor do desconto foi de {desconto}')