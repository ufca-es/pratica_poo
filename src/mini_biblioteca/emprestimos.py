from .usuarios import Usuario
from .livros import Livro

class Emprestimo:
    def __init__(self, livro: Livro, usuario: Usuario, ativo: bool = True):
        self._livro = livro
        self._usuario = usuario
        self._ativo = ativo

    @property
    def livro(self):
        return self._livro
    
    @livro.setter
    def livro(self, value):
        self._livro = value

    @property
    def usuario(self):
        return self._usuario
    
    @usuario.setter
    def usuario(self, value):
        self._usuario = value

    @property
    def ativo(self):
        return self._ativo
    
    @ativo.setter
    def ativo(self, value):
        self._ativo = value

    def emprestar(self):
        if not self._livro.disponivel:
            raise ValueError("Livro já emprestado.")
        self._livro.disponivel = False
        self._ativo = True
        print(f"Empréstimo do livro '{self._livro.titulo}' feito.")

    def devolver(self):
        self._livro.disponivel
        self._ativo = False
        print("Livro devolvido.")

    def __str__(self):
        status = "ativo" if self._ativo else "finalizado"
        disponivel = "disponível" if self._livro.disponivel else "emprestado"
        return f"Empréstimo({status}): {self._livro.titulo} para {self._usuario.nome} ({disponivel})"