# -*- coding: utf-8 -*
# fase3_fronteira.py — Fase 3: o nó de busca e a fronteira, feitos à mão.
# Rode com:  python fase3_fronteira.py
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# ----- PASSO 1: importar os dados ----
from Mapa import mapa_romenia, heuristica_bucareste


# ----- PASSO 2: montar o nó inicial e a fronteira ----
# Um nó é uma tupla com 4 posições: (f, g, cidade, caminho)
inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio] # Busca a heurística da cidade na variável 'inicio'
no_inicial = (g + h, g, inicio, [inicio])

fronteira = [no_inicial]
print('Fronteira no começo:', fronteira)


# ----- PASSO 3: tirar o primeiro nó da fronteira ----
no = fronteira.pop(0) # Retirou o primeiro nó da fronteira e alocou na variável no
f_atual, g_atual, cidade_atual, caminho = no # Como se trata de uma tupla, cada item da tupla é alocada em ordem na variável correspondente
print()
print('Nó retirado:', no)
print('  f =', f_atual, '| g =', g_atual, '| cidade =', cidade_atual, '| caminho =', caminho) # 366, 0, Arad, ['Arad']
print('Fronteira agora:', fronteira) # []
print("No: ", type(no))


# ----- PASSO 4: gerar os filhos (vizinhos) do nó retirado ----
for vizinho, custo_estrada in mapa_romenia[cidade_atual]: #No dicionário, o primeiro valor da tupla é o vizinho e o segundo é o valor do custo_estrada. Ex: ('Zerind', 75)
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho] # Busca a heurística do vizinho
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho] # Adiciona o vizinho ao caminho
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))
print()
print('Fronteira depois de expandir Arad (ordem de inserção):')
for item in fronteira:
    print('  ', item)


# ----- PASSO 5: ordenar a fronteira pelo f ----
fronteira.sort(key=lambda no: no[0]) # Ordena a fronteira pelo f (posição 0 da tupla)
print()
print('Fronteira ordenada pelo f (posição 0 da tupla):')
for item in fronteira:
    print('  ', item)


# ----- PASSO 6: o próximo nó a ser expandido ----
proximo = fronteira.pop(0) # Repetindo o passo da linha 19, mas agora com a fronteira já ordenada pelo menor f, ou seja, a cidade vizinha mais próxima do destino
print('Próximo nó a expandir:', proximo[2], 'com f =', proximo[0])
