valor_hora = float(input('informe o valor da hora trabalhada R$: ')) #5
horas_trab = int(input('informe quantas horas trabalha:')) #220
salario = valor_hora * horas_trab
print(f'Salário bruto: (R${valor_hora} * {horas_trab}): R${salario}')

if salario <= 900:
    percentual = 0
elif salario <= 1500:
    percentual = 0.05
elif salario<= 2500:  
    percentual = 0.1   
else:
    percentual = 0.2

ir = percentual * salario 
inss = 0.1 * salario
fgts = 0.11 * salario
total_desconto = ir + inss
salario_liquido = salario - total_desconto
print(f'(-) IR ({percentual * 100}%): R$ {ir}')
print(f'(-) INSS (10%): R$ {inss}')
print(f'FGTS (11%): R$ {fgts:.2f}')
print(f'Total de descontos: R$ {total_desconto:.2f}')
print(f'Salário Líquido: R$ {salario_liquido:.2f}')