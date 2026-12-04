#Desafios do Arnaldo

# 1 - Mude a ordenação para key=lambda no: heuristica_bucareste[no[2]] (só h).
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

"""
from Mapa import mapa_romenia, heuristica_bucareste

def busca_a_estrela(inicio, objetivo):
    #Devolve (caminho, custo) do melhor caminho, ou (None, infinito).
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: heuristica_bucareste[no[2]])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual == objetivo:
            return caminho, g_atual
        
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return None, float('inf')

caminho, custo = busca_a_estrela('Arad', 'Bucharest')
print('Caminho:', ' -> '.join(caminho))
print('Custo  :', custo, 'km')
print('Passos :', len(caminho) - 1, 'estradas')"""


from Mapa import mapa_romenia, heuristica_bucareste

def busca_a_estrela(inicio, objetivo):
    """Devolve (caminho, custo) do melhor caminho, ou (None, infinito)."""
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0) 
        
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

# 2 - Mova o teste de objetivo para dentro do for, logo depois de calcular novo_g. O resultado vira 450 km. Explique por quê com a árvore da Fase 6.
# R: Porque o sistema detectou a primeira cidade vizinha de Bucharest, ou seja, encontrou uma cidade com uma estrada direta para Bucharest pela primeira vez, e confirmou o objeito sem antes ter feito a soma do custo da estrada. 

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada

                if vizinho == objetivo:
                    return caminho + [vizinho], novo_g

                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return None, float('inf')

caminho, custo = busca_a_estrela('Arad', 'Bucharest')
print('Caminho:', ' -> '.join(caminho))
print('Custo  :', custo, 'km')
print('Passos :', len(caminho) - 1, 'estradas')
