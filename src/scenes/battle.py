# EM CONSTRUÇÃO 🚧
"""
Cena de batalha por turnos. Exibe o jogador e o inimigo com barras de HP/mana
e um menu de ações: Atacar, Habilidade, Item e Fugir.
"""


class Battle:
    """Tela de combate por turnos estilo Pokémon."""

    def __init__(self):
        # Referência ao sistema de combate que processa a lógica
        self.combat_system = None
        # Referência ao sistema de inventário para usar itens
        self.inventory_system = None
        # Jogador participante da batalha
        self.jogador = None
        # Inimigo encontrado nesta batalha
        self.inimigo = None
        # Opção selecionada no menu principal de batalha
        self.acao_selecionada = 0
        # Submenu ativo: None, "habilidades" ou "itens"
        self.submenu_ativo = None

    def iniciar(self, jogador, inimigo):
        # TODO: inicializar CombatSystem com os participantes e mostrar animação
        pass

    def tratar_eventos(self, eventos):
        # TODO: navegar menu de ações e confirmar escolha
        pass

    def desenhar(self, tela):
        # TODO: sprites, barras de HP/mana, menu de ações e log de batalha
        pass
