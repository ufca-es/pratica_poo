from .usuarios import Usuario
from .livros import Livro
from .emprestimos import Emprestimo

usuario1 = Usuario("Jayr", "001")
livro1 = Livro("Clean Code", "Linus Torvalds", "CL001")
emprestimo1 = Emprestimo(livro1, usuario1)

print(f"1. Livro criado: {livro1.titulo} - Disponível: {livro1.disponivel}")
emprestimo1.emprestar()
print(emprestimo1)
emprestimo1.devolver()
print(f"3. Livro devolvido - Disponível: {livro1.disponivel}")