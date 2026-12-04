# 🗺️ Busca A* — Mapa da Romênia (`astar-romenia`)

Implementação passo a passo do algoritmo de **Busca A\*** (*A-Star*) para encontrar o menor caminho entre **Arad** e **Bucareste**, baseado no problema clássico de Inteligência Artificial do livro *Artificial Intelligence: A Modern Approach* (Russell & Norvig, cap. 3).

Projeto desenvolvido em 6 fases progressivas para a disciplina de **Engenharia de Software**.

**Aluno:** [Alexandre Vieira Sabino](https://github.com/AleSabino963)  
**Professor:** [Arnaldo Napolitano Sanchez](https://github.com/arnaldonsanchez)

---

## 🚀 Como executar

Certifique-se de ter o **Python 3** instalado e execute o arquivo principal da Fase 6 a partir da raiz do projeto:

```bash
python Fases/a_estrela.py
```

---

## 📊 Resultado Esperado

Ao executar o algoritmo completo, a saída no terminal será:

```text
Caminho encontrado: Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
Custo real total: 418 km em 4 passos
Conferido: igual ao livro (418 km, 4 passos).
```

---

## 📂 Estrutura e Fases do Projeto

O desenvolvimento foi dividido entre os scripts de estudo (`Fases/`) e os exercícios práticos de fixação (`Desafios/`):

| Fase | Arquivos | Conteúdo |
|:---:|---|---|
| **1** | [`fase1_explorar.py`](./Fases/fase1_explorar.py) <br> [`desafio1.py`](./Desafios/desafio1.py) | Navegar nos dados do mapa e heurística <br> Exercícios da fase 1 |
| **2** | [`fase2_caminhos.py`](./Fases/fase2_caminhos.py) <br> [`desafio2.py`](./Desafios/desafio2.py) | Funções e cálculo de custo de caminho ($g$, $h$ e $f$) <br> Exercícios da fase 2 |
| **3** | [`fase3_fronteira.py`](./Fases/fase3_fronteira.py) <br> [`desafio3.py`](./Desafios/desafio3.py) | Criação do nó e ordenação da fronteira à mão <br> Exercícios da fase 3 |
| **4** | [`fase4_expandir.py`](./Fases/fase4_expandir.py) <br> [`desafio4.py`](./Desafios/desafio4.py) | Expansão de nós em função e controle de explorados <br> Exercícios da fase 4 |
| **5** | [`fase5_busca.py`](./Fases/fase5_busca.py) <br> [`desafio5.py`](./Desafios/desafio5.py) | O laço `while` completo da busca A* <br> Exercícios da fase 5 |
| **6** | [`a_estrela.py`](./Fases/a_estrela.py) <br> [`desafio6.py`](./Desafios/desafio6.py) | O programa completo e árvore de busca <br> Exercícios da fase 6 |