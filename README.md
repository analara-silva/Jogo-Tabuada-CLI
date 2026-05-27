# Jogo de Tabuada CLI

Um jogo de tabuada feito em Python para praticar multiplicação diretamente pelo terminal.

O projeto foi criado com foco em:
- treino de cálculo mental
- memorização da tabuada
- prática de lógica de programação
- aprendizado de Python para iniciantes

---

# Funcionalidades

- Modos de tabuada:
  - 1 ao 10
  - 1 ao 20
  - 10 ao 20
  - personalizado

- Perguntas aleatórias
- Sistema de acertos e erros
- Resultado final com porcentagem
- Interface via terminal (CLI)
- Uso da biblioteca `argparse`

---

# Tecnologias

- Python 3
- argparse

---

# Estrutura do Projeto

```text
tabuada-game/
│
├── main.py
├── game.py
├── questions.py
├── utils.py
└── README.md
```

---

# Como Funciona

O usuário escolhe um modo de tabuada.

O jogo gera multiplicações aleatórias dentro do intervalo escolhido.

Ao final:
- mostra quantidade de acertos
- mostra quantidade de erros
- calcula porcentagem de desempenho

---

# Modos Disponíveis

| Modo | Descrição |
|---|---|
| 1 ao 10 | Multiplicações entre 1 e 10 |
| 1 ao 20 | Multiplicações entre 1 e 20 |
| 10 ao 20 | Multiplicações entre 10 e 20 |
| Personalizado | Usuário escolhe intervalo |

---

# Quantidade de Perguntas

A quantidade de perguntas será baseada no tamanho do intervalo.

## Fórmula

```math
n = (max - min) + 1
```

```math
total = n²
```

### Exemplo

Modo:
- 10 ao 20

Quantidade de números:
- 11

Total de multiplicações possíveis:
- 121

---

# Exemplo de Execução

```bash
Escolha o modo:
1 - 1 ao 10
2 - 1 ao 20
3 - 10 ao 20
4 - Personalizado

> 3

Pergunta 1:
12 x 15 = ?
> 180

Correto!

Pergunta 2:
17 x 19 = ?
> 320

Errado!
Resposta correta: 323

Resultado final:
Acertos: 1/2
Erros: 1
Porcentagem: 50%
```

---

# Uso do Argparse

## Executar modo 10 ao 20

```bash
python main.py --mode 10-20
```

## Executar modo personalizado

```bash
python main.py --custom 5 15
```

---

# Regras do Jogo

- Apenas números inteiros
- Perguntas aleatórias
- Não repetir perguntas
- Respostas inválidas devem pedir nova entrada

---

# Funcionalidades Futuras

## Fácil
- Mostrar resposta correta ao errar
- Sistema de sequência de acertos
- Mensagens de desempenho

## Médio
- Estatísticas por tabuada
- Sistema de revisão inteligente
- Salvar recordes

## Avançado
- Interface colorida
- Cronômetro
- Modo sobrevivência
- Ranking

---

# Conceitos de Python Utilizados

- funções
- loops
- condicionais
- listas
- tuplas
- random
- argparse
- tratamento de erros

---

# Objetivo do Projeto

Além de ajudar na memorização da tabuada, este projeto também serve para praticar desenvolvimento de software e organização de código em Python.

---

# Possíveis Melhorias Futuras

O projeto pode evoluir para:
- interface gráfica
- aplicativo mobile
- versão web
- sistema de ranking online

---

# Licença

Projeto livre para estudos e aprendizado.