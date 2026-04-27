# Projeto Operações com Matrizes em Python

Este projeto expande a classe `Matriz` adicionando uma classe `Operacoes` que permite realizar cálculos básicos de álgebra linear entre duas matrizes.

## 🚀 Funcionalidades

### Classe `Matriz`
- Definir elementos da matriz.
- Exibir a matriz formatada.
- Verificar se é matriz linha, coluna ou quadrada.
- Obter a forma da matriz (ex: `2x3`).

### Classe `Operacoes`
- `soma()`: Soma duas matrizes de mesma dimensão.
- `subtracao()`: Subtrai duas matrizes de mesma dimensão.
- `multiplicacao()`: Multiplica duas matrizes compatíveis.
- `transposta(matriz)`: Retorna a transposta de uma matriz.


## 📌 Exemplo de Uso

```python
from operacoes import Operacoes

A = [
    [1, 2, 3],
    [4, 5, 6],
]

B = [
    [7, 8, 9],
    [10, 11, 12],
]

ope = Operacoes('A', A, 'B', B)

print("Soma:", ope.soma())
print("Subtração:", ope.subtracao())

C = [
    [1, 2],
    [3, 4],
    [5, 6],
]
ope2 = Operacoes('A', A, 'C', C)
print("Multiplicação:", ope2.multiplicacao())

print("Transposta de A:", ope.transposta(ope.m1))

Soma: [[8, 10, 12], [14, 16, 18]]
Subtração: [[-6, -6, -6], [-6, -6, -6]]
Multiplicação: [[22, 28], [49, 64]]
Transposta de A: [[1, 4], [2, 5], [3, 6]]

