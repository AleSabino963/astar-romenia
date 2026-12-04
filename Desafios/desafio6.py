#Desafios do Arnaldo

# 1 - Troque a heurística por zero: crie h_zero = {c: 0 for c in mapa_romenia} e passe-a para a busca.
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Mapa import mapa_romenia, heuristica_bucareste

h_zero = {c: 0 for c in mapa_romenia}

def resumo_fronteira(fronteira):
    return ', '.join(f'{cidade}({f})' for f, g, cidade, caminho in fronteira)

def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracao = 0

    if mostrar:
        print(f'--- Busca A* de {inicio} para {objetivo} ---')

    while fronteira:
        iteracao += 1
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if mostrar:
            print(f'{iteracao}. Expandindo: {cidade_atual} | '
                  f'g = {g_atual}, h = {heuristica[cidade_atual]} '
                  f'-> f = {f_atual}')
            
        if cidade_atual == objetivo:
            return caminho, g_atual, iteracao
        
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

        if mostrar:
            fronteira.sort(key=lambda no: no[0])
            print(f'   Fronteira:  {resumo_fronteira(fronteira)}\n')

    return None, float('inf'), iteracao

def main():
    caminho, custo, rodou= busca_a_estrela('Arad', 'Bucharest', mapa_romenia, h_zero)

    print()
    print('--- Resultado ---')
    if caminho:
        print('Caminho encontrado:', ' -> '.join(caminho))
        print(f'Custo real total: {custo} km em {len(caminho) - 1} passos\n')
        print(f'O programa rodou {rodou} vezes')
    else:
        print('Não foi possível encontrar um caminho.')

    print()
    print('--- Outras origens (sem rastro) ---')

# 2 - Rode a partir de Lugoj, Mehadia e Eforie e confira os custos no mapa da Figura 3.2.

    for origem in ['Eforie', 'Mehadia', 'Lugoj']:
        caminho, custo, rodou= busca_a_estrela(origem, 'Bucharest', mapa_romenia, h_zero, mostrar=False)
        print(f'{origem:<10} {custo:>4} km ({len(caminho) - 1:>2} passos)  ', ' -> '.join(caminho))

if __name__ == '__main__':
    main()
print('\n')
print('#################################### COMEÇO DO EXERCÍCIO 3 ####################################')
print('\n')

# 3 - Conte quantas vezes o laço roda e imprima no resultado.

caminho, custo, rodou= busca_a_estrela('Eforie', 'Bucharest', mapa_romenia, h_zero)

print()
print('--- Resultado ---')
if caminho:
    print('Caminho encontrado:', ' -> '.join(caminho))
    print(f'Custo real total: {custo} km em {len(caminho) - 1} passos')
    print(f'O programa rodou {rodou} vezes')
else:
    print('Não foi possível encontrar um caminho.')

print('\n')

caminho, custo, rodou= busca_a_estrela('Mehadia', 'Bucharest', mapa_romenia, h_zero)

print()
print('--- Resultado ---')
if caminho:
    print('Caminho encontrado:', ' -> '.join(caminho))
    print(f'Custo real total: {custo} km em {len(caminho) - 1} passos')
    print(f'O programa rodou {rodou} vezes')
else:
    print('Não foi possível encontrar um caminho.')

print('\n')

caminho, custo, rodou= busca_a_estrela('Lugoj', 'Bucharest', mapa_romenia, h_zero)

print()
print('--- Resultado ---')
if caminho:
    print('Caminho encontrado:', ' -> '.join(caminho))
    print(f'Custo real total: {custo} km em {len(caminho) - 1} passos')
    print(f'O programa rodou {rodou} vezes')
else:
    print('Não foi possível encontrar um caminho.')
