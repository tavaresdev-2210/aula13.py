nome = 'Lucas Tavares' 
altura = 1.80
peso = 77
imc = ...

#O Índice Massa Corporal (IMC) é calculado dividindo 
#o seu peso (em quilos) pela sua altura elevada ao quadrado (em metro)

imc = peso / (altura * altura )
imc = peso / (1.80 * 1.80) 
imc = 77 / (1.80 * 1.80)
print (nome, 'tem', altura ,'de altura',) 
print('pesa', peso , 'quilos e seu imc é')
print(imc) 

#formatacao de strings 
#"f-strings"
#so de colocar o f em na frente ja permite colocar variaveis que no caso por seriam { } dentro da linha 1 
linha_1 = f'{nome} tem {altura:.2f} de altura'
print(linha_1)
linha_2 = f'pesa {peso}  quilos e seu imc é'
print(linha_2)
linha_3 = f'{imc:.2f}'
print(linha_3)
