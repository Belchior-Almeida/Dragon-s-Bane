# EM CONSTRUÇÃO 🚧
"""
Entidade de inimigo. Carregada a partir do enemies.json.
Contém IA simples para escolha de ações em batalha.
"""


class Enemy:
    """Representa um inimigo encontrado na masmorra."""

    def __init__(self, id_inimigo):
        # Identificador único do inimigo (ex: "goblin", "dragon")
        self.id = id_inimigo
        # Nome exibido na tela de batalha
        self.nome = ""
        # Pontos de vida atual e máximo
        self.hp = 0
        self.hp_max = 0
        # Atributos de combate
        self.ataque = 0
        self.defesa = 0
        self.velocidade = 0
        # Recompensas ao ser derrotado
        self.experiencia = 0
        self.ouro = 0
        # Flag indicando se é chefe de fase
        self.eh_boss = False
        # Habilidades que pode usar em batalha
        self.habilidades = []

    def carregar_dados(self, dados_json):
        # TODO: preencher atributos a partir do dicionário lido do enemies.json
        pass

    def escolher_acao(self):
        # TODO: IA simples — escolher ataque básico ou habilidade aleatória
        pass
