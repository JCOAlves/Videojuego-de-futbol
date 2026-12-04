
import pygame
import sys 
from random import choice

from Objects.Balon import Balon
from Objects.Arquero import Arquero
from Objects.Porteria import Porteria

from Services.EscenarioJuego import EscenarioJuego
from Services.InterfazJuego import InterfazJuego


pygame.init()

dimensionesVentana = {
    "anchura": 950,
    "altura": 650
}

Ventana = pygame.display.set_mode((
    dimensionesVentana["anchura"],
    dimensionesVentana["altura"]
))

pygame.display.set_caption("Videojuego de Futbol")

relogio = pygame.time.Clock()

FPS = 60

velocidadeInicial = 3
velocidadeArquero = velocidadeInicial

pontuacao = 0
pontuacaoMaxima = 30

tipoInterfaz = "menu"

capturando = False

dadosArquero = {
    "pontoX": 200,
    "pontoY": 350,
    "anchura": 120,
    "altura": 200
}

dadosBalon = {
    "pontoX": 440,
    "pontoY": 580,
    "radioCirculo": 35
}

dadosPorteria = {
    "pontoX": 75,
    "pontoY": 190,
    "anchura": 800,
    "altura": 380
}


def criarObjetos():

    arquero = Arquero(
        dadosPorteria["pontoX"] + 200,
        dadosArquero["pontoY"],
        dadosArquero["anchura"],
        dadosArquero["altura"],
        choice(["izquierda", "derecha"])
    )

    balon = Balon(
        dadosBalon["pontoX"],
        dadosBalon["pontoY"],
        dadosBalon["radioCirculo"]
    )

    porteria = Porteria(
        dadosPorteria["pontoX"],
        dadosPorteria["pontoY"],
        dadosPorteria["anchura"],
        dadosPorteria["altura"]
    )

    return arquero, balon, porteria


arquero, balonFutbol, porteriaArquero = criarObjetos()


def reiniciarJuego():

    global arquero
    global balonFutbol
    global porteriaArquero
    global pontuacao
    global velocidadeArquero
    global tipoInterfaz
    global capturando

    pontuacao = 0

    velocidadeArquero = velocidadeInicial

    capturando = False

    arquero, balonFutbol, porteriaArquero = criarObjetos()

    tipoInterfaz = "juego"


def finalizarJuego():

    global tipoInterfaz

    tipoInterfaz = "derrota"


def iniciarVictoria():

    global tipoInterfaz

    tipoInterfaz = "victoria"


def processarChute(posicao):

    if (
        not balonFutbol.emTrajeto
        and arquero.direccionMovimento != "Paro"
        and not capturando
    ):

        balonFutbol.iniciarChute(posicao)


print("Videojuego de Futbol iniciado")


while True:

    relogio.tick(FPS)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            mouse = event.pos

            if tipoInterfaz == "menu":

                botoes = InterfazJuego(
                    Ventana,
                    "menu",
                    pontuacao
                )

                botaoPlay, botaoCreditos, botaoSalir = botoes

                if botaoPlay.collidepoint(mouse):

                    reiniciarJuego()

                elif botaoCreditos.collidepoint(mouse):

                    tipoInterfaz = "creditos"

                elif botaoSalir.collidepoint(mouse):

                    pygame.quit()
                    sys.exit()

            elif tipoInterfaz == "creditos":

                botaoVoltar = InterfazJuego(
                    Ventana,
                    "creditos",
                    pontuacao
                )

                if botaoVoltar.collidepoint(mouse):

                    tipoInterfaz = "menu"

            elif tipoInterfaz == "juego":

                processarChute(mouse)

            elif tipoInterfaz in ["derrota", "victoria"]:

                botoes = InterfazJuego(
                    Ventana,
                    tipoInterfaz,
                    pontuacao
                )

                botaoReintentar, botaoSalir = botoes

                if botaoReintentar.collidepoint(mouse):

                    reiniciarJuego()

                elif botaoSalir.collidepoint(mouse):

                    pygame.quit()
                    sys.exit()

        if event.type == pygame.KEYDOWN:

            if tipoInterfaz == "juego":

                if event.key in [pygame.K_LEFT, pygame.K_a]:

                    processarChute((
                        dadosPorteria["pontoX"] + 95,
                        325
                    ))

                elif event.key in [pygame.K_RIGHT, pygame.K_d]:

                    processarChute((
                        dadosPorteria["pontoX"] +
                        dadosPorteria["anchura"] - 95,
                        325
                    ))

                elif event.key in [pygame.K_UP, pygame.K_w]:

                    processarChute((
                        dadosBalon["pontoX"] + 35,
                        325
                    ))

                elif event.key == pygame.K_ESCAPE:

                    tipoInterfaz = "menu"

    if tipoInterfaz == "menu":

        EscenarioJuego(
            Ventana,
            dimensionesVentana["anchura"],
            dimensionesVentana["altura"],
            "menu"
        )

        InterfazJuego(
            Ventana,
            "menu",
            pontuacao
        )

    elif tipoInterfaz == "creditos":

        EscenarioJuego(
            Ventana,
            dimensionesVentana["anchura"],
            dimensionesVentana["altura"],
            "menu"
        )

        InterfazJuego(
            Ventana,
            "creditos",
            pontuacao
        )

    elif tipoInterfaz == "juego":

        EscenarioJuego(
            Ventana,
            dimensionesVentana["anchura"],
            dimensionesVentana["altura"],
            "juego"
        )

        porteriaArquero.iniciarPorteria(Ventana)

        if not capturando:

            arquero.defensaPorteria(
                velocidadeArquero,
                dadosPorteria["pontoX"],
                dadosPorteria["pontoX"] + dadosPorteria["anchura"]
            )

            balonFutbol.disparo()

            if (
                balonFutbol.emTrajeto
                and arquero.colisionArquero(balonFutbol)
            ):

                capturando = True

                arquero.direccionMovimento = "Paro"

                arquero.capturarBalon()

                balonFutbol.emTrajeto = False

            elif (
                not balonFutbol.emTrajeto
                and balonFutbol.progresso >= 1.0
            ):

                if porteriaArquero.areaGol.colliderect(balonFutbol.rect):

                    pontuacao += 1

                    velocidadeArquero = velocidadeInicial + (
                        pontuacao // 10
                    )

                    if pontuacao >= pontuacaoMaxima:

                        iniciarVictoria()

                else:

                    finalizarJuego()

                if tipoInterfaz == "juego":

                    balonFutbol.reiniciarBalon()

        arquero.iniciarArquero(Ventana)

        balonFutbol.iniciarBalon(Ventana)

        if tipoInterfaz == "juego":

            InterfazJuego(
                Ventana,
                "juego",
                pontuacao
            )

        if capturando and arquero.animacionTerminada:

            finalizarJuego()

    elif tipoInterfaz == "derrota":

        InterfazJuego(
            Ventana,
            "derrota",
            pontuacao
        )

    elif tipoInterfaz == "victoria":

        InterfazJuego(
            Ventana,
            "victoria",
            pontuacao
        )

    pygame.display.flip()
