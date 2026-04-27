class Matriz:
    def __init__(self, name):
        self.name = name
        self.t_line = 0
        self.t_col = 0
        
    def getName(self):
        return self.name
    
    def setElements(self, elements):
        self.elements = elements
    
    def getElements(self):
        return self.elements
    
    def setAtributos(self, atributo, value):
        setattr(self, atributo, value)
    
    def runner(self):
        line = 0
        col = 0
        self.t_line = len(self.getElements())
        
        dados = self.getElements()
        for l in dados:
            self.t_col = len(l)
            line +=1
            for c in l:
                col +=1
                print(f'{a.getName().lower()}{line}{col}={c}')
                self.setAtributos(f'{a.getName().lower()}{line}{col}', c)
            col = 0
        
    def getform(self):
        return f"{self.t_line}x{self.t_col}"

    def showMatrix(self):
        # imprime como matriz
        print(f"{self.name} =\r")
        for i, linha in enumerate(self.elements, start=1):
            linha_str = "   ".join(str(getattr(self, f"{a.getName().lower()}{i}{j}")) for j in range(1, len(linha)+1))
            print(f"| {linha_str} |")
    
    def is_matriz_linha(self):
        return (self.t_col > 1) and (self.t_line == 1)
    
    def is_matriz_coluna(self):
        return (self.t_col == 1) and (self.t_line > 1)
    
    def is_matriz_quadrada(self):
        return (self.t_col == self.t_line)

a = Matriz('A')
A = [
    [1,2,3],
    [4,5,6],

    ]
