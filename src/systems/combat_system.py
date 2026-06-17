# EM CONSTRUÇÃO 🚧
"""
Sistema de combate por turnos estilo Pokémon. Gerencia a ordem de ações,
cálculo de dano, efeitos de status e condição de fim de batalha.
"""


class CombatSystem:
    """Controla toda a lógica de batalha por turnos."""

    def __init__(self):
        # Participantes da batalha [jogador, inimigo]
        self.participantes = []
        # Índice do participante que deve agir neste turno
        self.turno_atual = 0
        # Histórico de mensagens geradas durante o combate
        self.log_batalha = []
        # Flag que indica se a batalha chegou ao fim
        self.batalha_encerrada = False
        # Resultado: "vitoria", "derrota" ou "fuga"
        self.resultado = None

    def iniciar_batalha(self, jogador, inimigo):
        # TODO: registrar participantes e determinar quem age primeiro (velocidade)
        pass

    def calcular_dano(self, atacante, defensor, habilidade):
        # TODO: fórmula: dano = ataque - defesa + variação aleatória pequena
        pass

    def verificar_fim_batalha(self):
        # TODO: retornar True se jogador ou inimigo chegou a 0 HP
        pass
