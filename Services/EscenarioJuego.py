
import pygame
import os


base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

caminhos = {
    "menu": os.path.join(
        base, "Sprites", "Escenario", "Escenario1.jpg"
    ),
    "juego": os.path.join(
        base, "Sprites", "Escenario", "Escenario2.jpg"
    )
}

cenarios = {}


def EscenarioJuego(ventana, anchuraVentana, alturaVentana, tipo="juego"):

    if tipo not in cenarios:

        imagem = pygame.image.load(caminhos[tipo]).convert()

        cenarios[tipo] = pygame.transform.scale(
            imagem,
            (anchuraVentana, alturaVentana)
        )

    ventana.blit(cenarios[tipo], (0, 0))
