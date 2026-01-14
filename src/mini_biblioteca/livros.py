class Livro:
    def __init__(self, titulo: str, autor: str, codigo: str, disponivel: bool = True):
        self._titulo = titulo
        self._autor = autor
        self._codigo = codigo
        self._disponivel = disponivel

    @property
    def titulo(self) -> str:
        return self._titulo

    @titulo.setter
    def titulo(self, value):
        self._titulo = value

    @property
    def autor(self) -> str:
        return self._autor

    @autor.setter
    def autor(self, value):
        self._autor = value

    @property
    def codigo(self):
        return self._codigo

    @codigo.setter
    def codigo(self, value):
        self._codigo = value

    @property
    def disponivel(self) -> bool:
        return self._disponivel

    @disponivel.setter
    def disponivel(self, value):
        self._disponivel = value