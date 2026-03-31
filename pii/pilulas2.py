def simularCrecimento(populacao, taxa, limite):
    anos = 0 
    while populacao <= limite:
        populacao = populacao * (1 + taxa)
        anos += 1
    return anos

p = float(input('População inicial: '))
t = float(input('Taxa (%): '))/100
l = float(input('Limite: '))

print(f'Anos={simularCrecimento(p,t,l)}')