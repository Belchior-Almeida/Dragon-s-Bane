# EM CONSTRUÇÃO 🚧
"""
Cena do menu principal. Exibe as opções de Novo Jogo, Continuar e Sair
com fundo animado e logo do jogo.
"""


class MainMenu:
    """Tela inicial do jogo com as opções principais."""

    def __init__(self):
        # Opções disponíveis no menu
        self.opcoes = ["Novo Jogo", "Continuar", "Sair"]
        # Índice da opção atualmente destacada
        self.opcao_selecionada = 0
        # Contador para animações do fundo
        self.timer_animacao = 0

    def tratar_eventos(self, eventos):
        # TODO: navegar opções com setas e confirmar com Enter/Espaço
        pass

    def atualizar(self):
        # TODO: incrementar timer e atualizar animações do fundo
        pass

    def desenhar(self, tela):
        # TODO: desenhar logo, lista de opções com destaque e fundo animado
        pass
