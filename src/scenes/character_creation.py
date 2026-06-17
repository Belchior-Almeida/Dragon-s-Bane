# EM CONSTRUÇÃO 🚧
"""
Cena de criação de personagem. Permite digitar o nome e escolher a classe
(Guerreiro, Mago ou Arqueiro) com prévia de atributos em tempo real.
"""


class CharacterCreation:
    """Tela de criação e customização do personagem do jogador."""

    def __init__(self):
        # Nome digitado pelo jogador (campo de texto)
        self.nome_jogador = ""
        # Classe selecionada: "warrior", "mage" ou "archer"
        self.classe_selecionada = None
        # Lista de classes carregadas do classes.json
        self.classes_disponiveis = []
        # Índice de navegação entre as classes
        self.indice_classe = 0

    def tratar_eventos(self, eventos):
        # TODO: digitar nome, navegar classes com setas e confirmar com Enter
        pass

    def confirmar_criacao(self):
        # TODO: validar nome não vazio e classe selecionada; criar Player
        pass

    def desenhar(self, tela):
        # TODO: desenhar campo de nome, cards de classe e painel de atributos
        pass
