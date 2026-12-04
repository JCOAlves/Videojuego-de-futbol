
import pygame
import os


class Porteria(pygame.sprite.Sprite):

    def __init__(self, pontoX, pontoY, anchura, altura):

        super().__init__()

        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        caminho = os.path.join(base, "Sprites", "Porteria.png")

        self.imagem = pygame.image.load(caminho).convert_alpha()

        self.imagem = pygame.transform.scale(
            self.imagem, (anchura, altura)
        )

        self.pontoX = pontoX
        self.pontoY = pontoY

        self.anchura = anchura
        self.altura = altura

        self.rect = self.imagem.get_rect(
            topleft=(pontoX, pontoY)
        )

        self.areaGol = pygame.Rect(
            pontoX + 75,
            pontoY + 20,
            anchura - 150,
            altura - 65
        )

    def iniciarPorteria(self, ventana):

        ventana.blit(self.imagem, self.rect)

    def colisionPorteria(self, bolan, pontuacao):

        if self.areaGol.colliderect(bolan.rect):
            pontuacao += 1

        return pontuacao
