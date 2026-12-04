
import pygame
import os


class Arquero(pygame.sprite.Sprite):

    def __init__(self, pontoX, pontoY, anchura, altura, direccionMovimento):
        super().__init__()

        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        caminhoMovimento = os.path.join(
            base, "Sprites", "Arquero", "movimentoLateral.png"
        )

        caminhoCaptura = os.path.join(
            base, "Sprites", "Arquero", "capturaBalon.png"
        )

        self.spriteMovimento = pygame.image.load(
            caminhoMovimento
        ).convert_alpha()

        self.spriteCaptura = pygame.image.load(
            caminhoCaptura
        ).convert_alpha()

        self.anchura = anchura
        self.altura = altura

        self.pontoX = pontoX
        self.pontoY = pontoY

        self.direccionMovimento = direccionMovimento

        self.velocidadeAnimacao = 100

        self.quadroAtual = 0
        self.ultimoTempo = pygame.time.get_ticks()

        self.estadoAnimacao = "movimiento"
        self.animacionTerminada = False

        self.framesMovimento = self.carregarFrames(
            self.spriteMovimento,
            6,
            2,
            0
        )

        self.framesCaptura = self.carregarFrames(
            self.spriteCaptura,
            4,
            4,
            0
        )

        self.imagem = self.framesMovimento[0]

        self.rect = self.imagem.get_rect(
            topleft=(pontoX, pontoY)
        )

    def carregarFrames(self, spritesheet, colunas, filas, linhaSelecionada=0):

        frames = []

        larguraQuadro = spritesheet.get_width() // colunas
        alturaQuadro = spritesheet.get_height() // filas

        for coluna in range(colunas):

            quadro = pygame.Surface(
                (larguraQuadro, alturaQuadro),
                pygame.SRCALPHA
            )

            quadro.blit(
                spritesheet,
                (0, 0),
                (
                    coluna * larguraQuadro,
                    linhaSelecionada * alturaQuadro,
                    larguraQuadro,
                    alturaQuadro
                )
            )

            quadro = pygame.transform.scale(
                quadro,
                (self.anchura, self.altura)
            )

            frames.append(quadro)

        return frames

    def atualizarAnimacao(self):

        tempoAtual = pygame.time.get_ticks()

        if tempoAtual - self.ultimoTempo >= self.velocidadeAnimacao:

            self.ultimoTempo = tempoAtual

            if self.estadoAnimacao == "movimiento":

                self.quadroAtual = (
                    self.quadroAtual + 1
                ) % len(self.framesMovimento)

                self.imagem = self.framesMovimento[self.quadroAtual]

            elif self.estadoAnimacao == "captura":

                if self.quadroAtual < len(self.framesCaptura) - 1:

                    self.quadroAtual += 1

                    self.imagem = self.framesCaptura[self.quadroAtual]

                else:

                    self.animacionTerminada = True

    def iniciarArquero(self, ventana):

        self.atualizarAnimacao()

        ventana.blit(self.imagem, self.rect)

    def capturarBalon(self):

        if self.estadoAnimacao != "captura":

            self.estadoAnimacao = "captura"
            self.quadroAtual = 0

            self.animacionTerminada = False

            self.ultimoTempo = pygame.time.get_ticks()

            self.imagem = self.framesCaptura[0]

    def moverArquero(self):

        if self.estadoAnimacao != "movimiento":

            self.estadoAnimacao = "movimiento"
            self.quadroAtual = 0

            self.animacionTerminada = False

            self.ultimoTempo = pygame.time.get_ticks()

            self.imagem = self.framesMovimento[0]

    def defensaPorteria(self, movimiento, minimo, maximo):

        if self.direccionMovimento == "Paro":
            return

        self.moverArquero()

        if self.direccionMovimento == "derecha":

            self.pontoX += movimiento

        elif self.direccionMovimento == "izquierda":

            self.pontoX -= movimiento

        if self.pontoX >= maximo - self.anchura:

            self.pontoX = maximo - self.anchura
            self.direccionMovimento = "izquierda"

        elif self.pontoX <= minimo:

            self.pontoX = minimo
            self.direccionMovimento = "derecha"

        self.rect.x = int(self.pontoX)

    def colisionArquero(self, bolan):

        return self.rect.colliderect(bolan.rect)
