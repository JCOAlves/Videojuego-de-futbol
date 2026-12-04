
import pygame
import os


class Balon(pygame.sprite.Sprite):

    def __init__(self, pontoX, pontoY, radioCirculo):

        super().__init__()

        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        caminho = os.path.join(base, "Sprites", "Balon.png")

        self.imagem = pygame.image.load(caminho).convert_alpha()

        tamanho = radioCirculo * 2

        self.imagem = pygame.transform.scale(
            self.imagem, (tamanho, tamanho)
        )

        self.pontoX = pontoX
        self.pontoY = pontoY

        self.origemX = pontoX
        self.origemY = pontoY

        self.radioCirculo = radioCirculo

        self.rect = self.imagem.get_rect(
            topleft=(pontoX, pontoY)
        )

        self.emTrajeto = False
        self.progresso = 0.0

        self.alvoX = 0
        self.alvoY = 0

        self.alturaParabola = 100
        self.velocidade = 0.025

    def iniciarBalon(self, ventana):

        ventana.blit(self.imagem, self.rect)

    def iniciarChute(self, coordsGol):

        if self.emTrajeto:
            return

        self.alvoX = coordsGol[0]
        self.alvoY = coordsGol[1]

        self.progresso = 0.0
        self.emTrajeto = True

    def disparo(self):

        if self.emTrajeto:

            self.progresso += self.velocidade

            if self.progresso >= 1.0:

                self.progresso = 1.0
                self.emTrajeto = False

            self.pontoX = self.origemX + (
                self.alvoX - self.origemX
            ) * self.progresso

            yLinear = self.origemY + (
                self.alvoY - self.origemY
            ) * self.progresso

            arco = (
                4 * self.alturaParabola *
                self.progresso *
                (1 - self.progresso)
            )

            self.pontoY = yLinear - arco

            self.rect.x = int(self.pontoX)
            self.rect.y = int(self.pontoY)

    def reiniciarBalon(self):

        self.pontoX = self.origemX
        self.pontoY = self.origemY

        self.rect.topleft = (
            self.origemX,
            self.origemY
        )

        self.progresso = 0.0
        self.emTrajeto = False

        self.alvoX = 0
        self.alvoY = 0
