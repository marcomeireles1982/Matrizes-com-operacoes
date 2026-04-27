from src.operacoes import Operacoes

A = [
    [1, 2, 3],
    [4, 5, 6],
]

B = [
    [7, 8, 9],
    [10, 11, 12],
]

ope = Operacoes('A', A, 'B', B)

print("Soma:")
print(ope.soma())

print("Subtração:")
print(ope.subtracao())

print("Multiplicação:")
C = [
    [1, 2],
    [3, 4],
    [5, 6],
]
ope2 = Operacoes('A', A, 'C', C)
print(ope2.multiplicacao())

print("Transposta de A:")
print(ope.transposta(ope.m1))
