
import unittest
from src.operacoes import Operacoes

class TestOperacoes(unittest.TestCase):

    def setUp(self):
        self.A = [
            [1, 2, 3],
            [4, 5, 6],
        ]
        self.B = [
            [7, 8, 9],
            [10, 11, 12],
        ]
        self.ope = Operacoes('A', self.A, 'B', self.B)

    def test_soma(self):
        esperado = [[8, 10, 12], [14, 16, 18]]
        self.assertEqual(self.ope.soma(), esperado)

    def test_subtracao(self):
        esperado = [[-6, -6, -6], [-6, -6, -6]]
        self.assertEqual(self.ope.subtracao(), esperado)

    def test_multiplicacao(self):
        C = [
            [1, 2],
            [3, 4],
            [5, 6],
        ]
        ope2 = Operacoes('A', self.A, 'C', C)
        esperado = [[22, 28], [49, 64]]
        self.assertEqual(ope2.multiplicacao(), esperado)

    def test_transposta(self):
        esperado = [[1, 4], [2, 5], [3, 6]]
        self.assertEqual(self.ope.transposta(self.ope.m1), esperado)

if __name__ == '__main__':
    unittest.main()
