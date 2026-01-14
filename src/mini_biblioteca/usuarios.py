class Usuario:
    def __init__(self, nome: str, id_usuario: str):
        self._nome = nome
        self._id_usuario = id_usuario

    @property
    def nome(self):
        return self._nome
    
    @nome.setter
    def nome(self, value):
        self._nome = value

    @property
    def id_usuario(self):
        return self.id_usuario
    
    @id_usuario.setter
    def id_usuario(self, value):
        self._id_usuario = value
