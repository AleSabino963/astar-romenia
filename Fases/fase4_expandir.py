# -*- coding: utf-8 -*
# fase4_expandir.py — Fase 4: transformar a expansão em função e repetir à mão.
# Rode com:  python fase4_expandir.py
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# ----- PASSO 1: importar os dados ----
from Mapa import mapa_romenia, heuristica_bucareste


# ----- PASSO 2: função que mostra a fronteira de forma resumida ----
def mostrar_fronteira(fronteira):
    """Imprime cada nó da fronteira como Cidade(f)."""
    partes = []
    for f, g, cidade, caminho in fronteira:
        partes.append(f'{cidade}({f})') 
    print('   Fronteira:', ', '.join(partes))


# ----- PASSO 3: função que expande um nó ----
def expandir(no, explorados):
    """Devolve a lista de nós filhos, pulando cidades já exploradas."""
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []
    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        if vizinho in explorados:
            continue # Pula o resto do bloco para evitar repetir cidades já exploradas
        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        filhos.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return filhos


# ----- PASSO 4: preparar a fronteira e o conjunto de explorados ----
inicio = 'Arad'
fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
explorados = set() # Guarda as cidades já exploradas, e rápido para verificar se uma cidade já foi explorada


# ----- PASSO 5: repetir três rodadas à mão (ainda sem while) ----
for rodada in [1, 2, 3]: #Faz três rodadas, expandindo o nó com menor f da fronteira, e mostrando a fronteira depois de cada expansão.
    fronteira.sort(key=lambda no: no[0])
    no = fronteira.pop(0)
    cidade = no[2]
    explorados.add(cidade)
    print(f'Rodada {rodada}: expandindo {cidade} (Restante + Andado(f): {no[0]}, Andado(g): {no[1]})')
    fronteira += expandir(no, explorados)
    mostrar_fronteira(fronteira)
    print('   Explorados:', sorted(explorados))
    print()
