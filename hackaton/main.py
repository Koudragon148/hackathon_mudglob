import pgzrun
import random

WIDTH = 1000
HEIGHT = 650

estado = "titulo"

vida_terra = 100
vida_mudancas = 100
fase = 1

mensagem = "Escolha uma ação!"

ataques_disponiveis = []


# PERSONAGENS

terra = Actor("terra")
terra.pos = (220, 300)

mudancas = Actor("mudancas_globais")
mudancas.pos = (770, 250)


# ATAQUES
#
# dano = quanto reduz das Mudanças Globais
# cura = quanto aumenta as Mudanças Globais

ataques = [
    {
        "nome": "Energia Renovável",
        "dano": 10,
        "cura": 20
    },

    {
        "nome": "Reflorestamento",
        "dano": 8,
        "cura": 15
    },

    {
        "nome": "Reciclagem",
        "dano": 4,
        "cura": 10
    },

    {
        "nome": "Transporte Sustentável",
        "dano": 6,
        "cura": 15
    },

    {
        "nome": "Desmatamento",
        "dano": 0,
        "cura": 20
    },

    {
        "nome": "Queima de Combustíveis Fósseis",
        "dano": 0,
        "cura": 25
    },

    {
        "nome": "Queimadas",
        "dano": 0,
        "cura": 20
    },

    {
        "nome": "Desperdício de Recursos",
        "dano": 0,
        "cura": 15
    }
]


def escolher_ataques():
    global ataques_disponiveis

    ataques_disponiveis = random.sample(ataques, 3)


def draw():
    screen.clear()

    if estado == "titulo":
        desenhar_titulo()

    elif estado == "batalha":
        desenhar_batalha()

    elif estado == "fim":
        desenhar_fim()


def desenhar_titulo():

    screen.fill((15, 40, 70))

    screen.draw.text(
        "BATALHA PELO PLANETA",
        center=(500, 100),
        fontsize=55,
        color="white"
    )

    screen.draw.text(
        "TERRA",
        center=(500, 180),
        fontsize=40,
        color="lightgreen"
    )

    screen.draw.text(
        "VS",
        center=(500, 230),
        fontsize=35,
        color="yellow"
    )

    screen.draw.text(
        "MUDANÇAS GLOBAIS",
        center=(500, 280),
        fontsize=40,
        color="red"
    )

    screen.draw.text(
        "A Terra precisa enfrentar as mudanças globais.",
        center=(500, 360),
        fontsize=25,
        color="white"
    )

    screen.draw.text(
        "Alguns ataques ajudam o planeta.",
        center=(500, 400),
        fontsize=23,
        color="lightgreen"
    )

    screen.draw.text(
        "Outros representam ações que pioram o problema.",
        center=(500, 435),
        fontsize=23,
        color="orange"
    )

    screen.draw.filled_rect(
        Rect((350, 500), (300, 70)),
        (40, 120, 70)
    )

    screen.draw.text(
        "CLIQUE PARA COMEÇAR",
        center=(500, 535),
        fontsize=25,
        color="white"
    )


def desenhar_barra_vida(x, y, largura, vida, cor):

    screen.draw.filled_rect(
        Rect((x, y), (largura, 25)),
        "gray"
    )

    largura_vida = largura * vida / 100

    if largura_vida > 0:

        screen.draw.filled_rect(
            Rect((x, y), (largura_vida, 25)),
            cor
        )


def desenhar_batalha():

    # FUNDO

    screen.blit(
        "fundo",
        (0, 0)
    )

    # PERSONAGENS

    terra.draw()
    mudancas.draw()

    # NOME DA TERRA

    screen.draw.text(
        "TERRA",
        center=(220, 100),
        fontsize=35,
        color="white"
    )

    screen.draw.text(
        "VIDA: " + str(vida_terra),
        center=(220, 135),
        fontsize=25,
        color="white"
    )

    # NOME DO OPONENTE

    screen.draw.text(
        "MUDANÇAS GLOBAIS",
        center=(770, 100),
        fontsize=30,
        color="white"
    )

    screen.draw.text(
        "VIDA: " + str(vida_mudancas) + "%",
        center=(770, 135),
        fontsize=25,
        color="white"
    )

    # BARRA DA TERRA

    desenhar_barra_vida(
        80,
        155,
        280,
        vida_terra,
        "green"
    )

    # BARRA DAS MUDANÇAS GLOBAIS

    desenhar_barra_vida(
        630,
        155,
        280,
        vida_mudancas,
        "red"
    )

    # CAIXA DE MENSAGEM

    screen.draw.filled_rect(
        Rect((80, 420), (840, 75)),
        (20, 30, 45)
    )

    screen.draw.text(
        mensagem,
        center=(500, 457),
        fontsize=22,
        color="white"
    )

    # BOTÕES DE ATAQUE

    for i in range(3):

        x = 80 + i * 285

        screen.draw.filled_rect(
            Rect((x, 520), (260, 80)),
            (230, 230, 230)
        )

        screen.draw.text(
            str(i + 1) + " - " + ataques_disponiveis[i]["nome"],
            center=(x + 130, 560),
            fontsize=19,
            color="black"
        )


def desenhar_fim():

    screen.fill((15, 30, 50))

    if vida_mudancas <= 0:

        screen.draw.text(
            "A TERRA VENCEU!",
            center=(500, 180),
            fontsize=55,
            color="lightgreen"
        )

        screen.draw.text(
            "As ações sustentáveis reduziram",
            center=(500, 280),
            fontsize=28,
            color="white"
        )

        screen.draw.text(
            "as Mudanças Globais.",
            center=(500, 320),
            fontsize=28,
            color="white"
        )

    else:

        screen.draw.text(
            "AS MUDANÇAS GLOBAIS VENCERAM!",
            center=(500, 180),
            fontsize=45,
            color="red"
        )

        screen.draw.text(
            "As ações prejudiciais fortaleceram",
            center=(500, 280),
            fontsize=28,
            color="white"
        )

        screen.draw.text(
            "as Mudanças Globais.",
            center=(500, 320),
            fontsize=28,
            color="white"
        )

    screen.draw.filled_rect(
        Rect((350, 450), (300, 70)),
        (50, 100, 150)
    )

    screen.draw.text(
        "JOGAR NOVAMENTE",
        center=(500, 485),
        fontsize=25,
        color="white"
    )


def atacar(numero):

    global vida_mudancas
    global vida_terra
    global mensagem
    global estado
    global fase

    ataque = ataques_disponiveis[numero]

    # ATAQUE POSITIVO

    if ataque["dano"] > 0:

        vida_mudancas = vida_mudancas - ataque["dano"]
        vida_terra = vida_terra + ataque["cura"]

        if vida_mudancas < 0:
            vida_mudancas = 0
        if vida_terra > 100:
            vida_terra = 100

        mensagem = (
            ataque["nome"]
            + " foi efetivo! As Mudanças Globais perderam "
            + str(ataque["dano"])
            + "% de vida."
        )

    # ATAQUE NEGATIVO

    else:
        if fase == 1:
            vida_mudancas = vida_mudancas + ataque["cura"]
        if fase == 2:
            vida_mudancas = vida_mudancas + ataque["cura"] + 5
        if fase == 3:
            vida_mudancas = vida_mudancas + ataque["cura"] + 10

        if vida_mudancas > 100:
            vida_mudancas = 100

        mensagem = (
            ataque["nome"]
            + " NÃO foi efetivo! As Mudanças Globais recuperaram "
            + str(ataque["cura"])
            + "% de vida."
        )

    # VERIFICA SE A BATALHA TERMINOU

    if vida_mudancas <= 0:
        if fase == 1:
            fase = 2
            vida_mudancas = 100
            vida_terra = 100
            mensagem = "Escolha uma ação!"
            escolher_ataques()
        elif fase == 2:
            fase = 3
            vida_mudancas = 100
            vida_terra = 100
            mensagem = "Escolha uma ação!"
            escolher_ataques()
        else:
            estado = "fim"

    else:

        # CONTRA-ATAQUE DAS MUDANÇAS GLOBAIS
        dano = 0
        if fase == 1:
            dano = random.randint(5, 10)
        if fase == 2:
            dano = random.randint(10, 15)
        if fase == 3:
            dano = random.randint(15, 20)

        vida_terra = vida_terra - dano

        if vida_terra < 0:
            vida_terra = 0

        mensagem = (
            mensagem
            + " As Mudanças Globais causaram "
            + str(dano)
            + " de dano à Terra."
        )

        if vida_terra <= 0:

            estado = "fim"

        else:

            # NOVOS ATAQUES ALEATÓRIOS

            escolher_ataques()


def on_mouse_down(pos):

    global estado
    global vida_terra
    global vida_mudancas
    global mensagem
    global fase

    # TELA DE TÍTULO

    if estado == "titulo":

        estado = "batalha"

        vida_terra = 100
        vida_mudancas = 100
        fase = 1

        mensagem = "Escolha uma ação!"

        escolher_ataques()

    # TELA DE BATALHA

    elif estado == "batalha":

        # PRIMEIRO ATAQUE

        if 80 <= pos[0] <= 340 and 520 <= pos[1] <= 600:

            atacar(0)

        # SEGUNDO ATAQUE

        elif 365 <= pos[0] <= 625 and 520 <= pos[1] <= 600:

            atacar(1)

        # TERCEIRO ATAQUE

        elif 650 <= pos[0] <= 910 and 520 <= pos[1] <= 600:

            atacar(2)

    # TELA FINAL

    elif estado == "fim":

        if 350 <= pos[0] <= 650 and 450 <= pos[1] <= 520:

            vida_terra = 100
            vida_mudancas = 100
            fase = 1

            mensagem = "Escolha uma ação!"

            escolher_ataques()

            estado = "batalha"


pgzrun.go()