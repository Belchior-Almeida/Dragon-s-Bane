# EM CONSTRUÇÃO 🚧
"""
Entidade do jogador. Contém atributos, inventário e habilidades
carregados a partir da classe escolhida na criação de personagem.
"""


class Player:
    """Representa o herói controlado pelo jogador."""

    def __init__(self, nome, classe):
        # Nome do personagem
        self.nome = nome
        # Classe escolhida (guerreiro, mago, arqueiro)
        self.classe = classe
        # Pontos de vida atual e máximo
        self.hp = 0
        self.hp_max = 0
        # Pontos de mana atual e máximo
        self.mana = 0
        self.mana_max = 0
        # Atributos de combate
        self.ataque = 0
        self.defesa = 0
        self.velocidade = 0
        # Progressão do personagem
        self.nivel = 1
        self.experiencia = 0
        # Habilidades disponíveis para uso em batalha
        self.habilidades = []
        # Referência ao sistema de inventário
        self.inventario = []

    def carregar_da_classe(self, dados_classe):
        # TODO: preencher atributos a partir do dicionário lido do classes.json
        pass

    def ganhar_experiencia(self, quantidade):
        # TODO: adicionar XP e chamar subir_nivel() se atingir o limite
        pass

    def subir_nivel(self):
        # TODO: incrementar nível e aumentar atributos proporcionalmente
        pass
