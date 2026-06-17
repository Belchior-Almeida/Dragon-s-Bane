# EM CONSTRUÇÃO 🚧
"""
Interface da tela de batalha. Exibe nomes, barras de HP/mana de ambos os
combatentes, menu de ações e caixa de texto com o log do combate.
"""


class BattleUI:
    """Componentes visuais exibidos durante o combate por turnos."""

    def __init__(self):
        # Referências aos combatentes para exibir atributos
        self.jogador = None
        self.inimigo = None
        # Opções do menu principal de batalha
        self.opcoes_menu = ["Atacar", "Habilidade", "Item", "Fugir"]
        # Índice da opção atualmente selecionada
        self.opcao_selecionada = 0
        # Fila de mensagens do log de batalha (máximo 3 visíveis)
        self.mensagens = []

    def adicionar_mensagem(self, texto):
        # TODO: inserir texto no log e remover mensagens antigas se ultrapassar 3
        pass

    def desenhar(self, tela):
        # TODO: barras de HP/mana, sprites, menu de ações e caixa de log
        pass
