
import pygame


BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
AZUL = (20, 80, 150)
AZUL_CLARO = (40, 130, 210)
AMARILLO = (255, 220, 0)
DORADO = (255, 180, 0)
ROJO = (200, 40, 40)
VERDE = (30, 150, 70)





def dibujarTexto(ventana, texto, tamanho, color, x, y):

    fuente = pygame.font.SysFont("arial", tamanho, True)

    superficie = fuente.render(texto, True, color)
    contorno = fuente.render(texto, True, (0, 0, 0))

    rect = superficie.get_rect(center=(x, y))

    for deslocamentoX, deslocamentoY in [
        (-1, -1), (1, -1), (-1, 1), (1, 1)
    ]:

        ventana.blit(
            contorno,
            rect.move(deslocamentoX, deslocamentoY)
        )

    ventana.blit(superficie, rect)


def dibujarBoton(ventana, texto, rect, color=AMARILLO):

    pygame.draw.rect(
        ventana,
        color,
        rect,
        border_radius=15
    )

    pygame.draw.rect(
        ventana,
        BLANCO,
        rect,
        width=2,
        border_radius=15
    )

    dibujarTexto(
        ventana,
        texto,
        27,
        NEGRO,
        rect.centerx,
        rect.centery
    )


def dibujarTrofeo(ventana, x, y):

    pygame.draw.rect(
        ventana,
        DORADO,
        (x - 35, y, 70, 65),
        border_radius=12
    )

    pygame.draw.arc(
        ventana,
        DORADO,
        (x - 65, y + 5, 45, 55),
        1.5,
        4.8,
        10
    )

    pygame.draw.arc(
        ventana,
        DORADO,
        (x + 20, y + 5, 45, 55),
        -1.7,
        1.5,
        10
    )

    pygame.draw.rect(
        ventana,
        DORADO,
        (x - 9, y + 60, 18, 25)
    )

    pygame.draw.rect(
        ventana,
        DORADO,
        (x - 40, y + 83, 80, 15),
        border_radius=5
    )

    pygame.draw.circle(
        ventana,
        AMARILLO,
        (x, y + 30),
        12
    )


def InterfazJuego(ventana, tipo, pontuacao=0):

    largura = ventana.get_width()
    altura = ventana.get_height()

    centroX = largura // 2

    if tipo == "menu":

        dibujarTexto(
            ventana,
            "FUTBOL GAME",
            65,
            BLANCO,
            centroX,
            130
        )

        dibujarTexto(
            ventana,
            "¡Demuestra que eres el mejor!",
            25,
            AMARILLO,
            centroX,
            195
        )

        botaoPlay = pygame.Rect(
            centroX - 125, 270, 250, 65
        )

        botaoCreditos = pygame.Rect(
            centroX - 125, 365, 250, 65
        )

        botaoSalir = pygame.Rect(
            centroX - 125, 460, 250, 65
        )

        dibujarBoton(ventana, "JUGAR", botaoPlay)
        dibujarBoton(ventana, "CREDITOS", botaoCreditos, BLANCO)
        dibujarBoton(ventana, "SALIR", botaoSalir, ROJO)

        return botaoPlay, botaoCreditos, botaoSalir

    elif tipo == "creditos":

        dibujarTexto(
            ventana,
            "CREDITOS",
            55,
            AMARILLO,
            centroX,
            130
        )

        dibujarTexto(
            ventana,
            "Desarrollado por:",
            30,
            BLANCO,
            largura//2,
            220
        )

        nombres = [
            "Afonso Silva",
            "Breno Gusmão",
            "Davi Galdino",
            "Guilherme Narciso",
            "Júlio César",
        ]

        for i, nombre in enumerate(nombres):
            dibujarTexto(
                ventana,
                nombre,
                25,
                BLANCO,
                largura//2,
                280 + (i * 40)
            )

        botaoVoltar = pygame.Rect(
            centroX - 110, 465, 220, 60
        )

        dibujarBoton(ventana, "VOLVER", botaoVoltar)

        return botaoVoltar

    elif tipo == "juego":

        painel = pygame.Rect(20, 15, 260, 65)

        pygame.draw.rect(
            ventana,
            BLANCO,
            painel,
            border_radius=12
        )

        pygame.draw.rect(
            ventana,
            NEGRO,
            painel,
            width=3,
            border_radius=12
        )

        dibujarTexto(
            ventana,
            f"GOLES: {pontuacao}",
            32,
            NEGRO,
            150,
            47
        )

    elif tipo == "derrota":

        ventana.fill(AZUL)

        dibujarTexto(
            ventana,
            "¡FIN DEL JUEGO!",
            55,
            ROJO,
            centroX,
            150
        )

        dibujarTexto(
            ventana,
            f"Goles conseguidos: {pontuacao}",
            30,
            BLANCO,
            centroX,
            240
        )

        dibujarTexto(
            ventana,
            "¡No te rindas, inténtalo otra vez!",
            24,
            AMARILLO,
            centroX,
            300
        )

        botaoReintentar = pygame.Rect(
            centroX - 140, 390, 280, 65
        )

        botaoSalir = pygame.Rect(
            centroX - 140, 485, 280, 65
        )

        dibujarBoton(
            ventana,
            "INTENTAR DE NUEVO",
            botaoReintentar
        )

        dibujarBoton(
            ventana,
            "SALIR",
            botaoSalir,
            ROJO
        )

        return botaoReintentar, botaoSalir

    elif tipo == "victoria":

        ventana.fill(AZUL)

        dibujarTrofeo(
            ventana,
            centroX,
            120
        )

        dibujarTexto(
            ventana,
            "¡FELICIDADES!",
            50,
            AMARILLO,
            centroX,
            255
        )

        dibujarTexto(
            ventana,
            "¡HAS GANADO!",
            55,
            BLANCO,
            centroX,
            325
        )

        dibujarTexto(
            ventana,
            "¡Eres el campeon!",
            28,
            AMARILLO,
            centroX,
            385
        )

        botaoReintentar = pygame.Rect(
            centroX - 140, 455, 280, 60
        )

        botaoSalir = pygame.Rect(
            centroX - 140, 535, 280, 60
        )

        dibujarBoton(
            ventana,
            "JUGAR DE NUEVO",
            botaoReintentar
        )

        dibujarBoton(
            ventana,
            "SALIR",
            botaoSalir,
            ROJO
        )

        return botaoReintentar, botaoSalir
