#Desafios do Arnaldo

# 1 - Copie o Passo 4 e expanda Sibiu à mão (Linha 38)
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Mapa import mapa_romenia, heuristica_bucareste

inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])

fronteira = [no_inicial]
print('Fronteira no começo:', fronteira)

no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no

for vizinho, custo_estrada in mapa_romenia[cidade_atual]: 
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho] 
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))
print()
print('Fronteira depois de expandir ' + cidade_atual + ' (ordem de inserção):')
for item in fronteira:
    print('  ', item)

fronteira.sort(key=lambda no: no[0])
print()
print('Fronteira ordenada pelo f (posição 0 da tupla):')
for item in fronteira:
    print('  ', item)

proximo = fronteira.pop(0)
print('Próximo nó a expandir:', proximo[2], 'com f =', proximo[0])

print('\n\nProcurando o problema do desafio 1: ', g_atual) # Encontrei!!! Variável estava com o valor do no_inicial

##################################################################

f_atual, g_atual, cidade_atual, caminho = proximo

for vizinho, custo_estrada in mapa_romenia['Sibiu']: 
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho] 
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))
print()
print('Fronteira depois de expandir ' + cidade_atual + ' (ordem de inserção):')
for item in fronteira:
    print('  ', item)

fronteira.sort(key=lambda no: no[0])
print()
print('Fronteira ordenada pelo f (posição 0 da tupla):')
for item in fronteira:
    print('  ', item)

# 2 - Ordene por no[1] (o g) em vez de no[0]. Que nó sai primeiro?

fronteira.sort(key=lambda no: no[1])
print()
print('Fronteira ordenada pelo g (posição 1 da tupla):')
for item in fronteira:
    print('  ', item)
