from src.matriz import Matriz

class Operacoes:
    def __init__(self, name_m1, elements_m1, name_m2, elements_m2):
        self.m1 = Matriz(name_m1)
        self.m2 = Matriz(name_m2)
        
        self.m1.setElements(elements_m1)
        self.m2.setElements(elements_m2)
        
        self.m1.runner()
        self.m2.runner()
    
    def getElements(self):
        return self.m1.getElements(), self.m2.getElements()
    
    def soma(self):
        if self.m1.t_line == self.m2.t_line and self.m1.t_col == self.m2.t_col:
            result = []
            for i in range(self.m1.t_line):
                linha = []
                for j in range(self.m1.t_col):
                    linha.append(self.m1.elements[i][j] + self.m2.elements[i][j])
                result.append(linha)
            return result
        else:
            raise ValueError("As matrizes devem ter a mesma dimensão para soma.")
    
    def subtracao(self):
        if self.m1.t_line == self.m2.t_line and self.m1.t_col == self.m2.t_col:
            result = []
            for i in range(self.m1.t_line):
                linha = []
                for j in range(self.m1.t_col):
                    linha.append(self.m1.elements[i][j] - self.m2.elements[i][j])
                result.append(linha)
            return result
        else:
            raise ValueError("As matrizes devem ter a mesma dimensão para subtração.")
    
    def multiplicacao(self):
        if self.m1.t_col == self.m2.t_line:
            result = []
            for i in range(self.m1.t_line):
                linha = []
                for j in range(self.m2.t_col):
                    soma = 0
                    for k in range(self.m1.t_col):
                        soma += self.m1.elements[i][k] * self.m2.elements[k][j]
                    linha.append(soma)
                result.append(linha)
            return result
        else:
            raise ValueError("Número de colunas da primeira matriz deve ser igual ao número de linhas da segunda.")
    
    def transposta(self, matriz):
        result = []
        for i in range(matriz.t_col):
            linha = []
            for j in range(matriz.t_line):
                linha.append(matriz.elements[j][i])
            result.append(linha)
        return result


