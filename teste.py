import pygame
import sys
import random

pygame.init()

tela = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Jogo de Coleta")

# Jogador (Quadrado Vermelho)
x = 300
y = 200
velocidade = 5

# Moeda (Quadrado Amarelo)
moeda_x = random.randint(50, 550)
moeda_y = random.randint(50, 350)

# Placar
pontos = 0
fonte = pygame.font.SysFont(None, 40)

while True:
    tela.fill((0, 0, 0))

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        x -= velocidade
    if teclas[pygame.K_RIGHT]:
        x += velocidade
    if teclas[pygame.K_UP]:
        y -= velocidade
    if teclas[pygame.K_DOWN]:
        y += velocidade

    # Desenha o Jogador (Vermelho) e a Moeda (Amarela)
    jogador_rect = pygame.draw.rect(tela, (255, 0, 0), (x, y, 40, 40))
    moeda_rect = pygame.draw.rect(tela, (255, 255, 0), (moeda_x, moeda_y, 20, 20))

    # Testando a colisão (Se o vermelho encostar no amarelo)
    if j_rect := jogador_rect.colliderect(moeda_rect):
        pontos += 1
        moeda_x = random.randint(50, 550)
        moeda_y = random.randint(50, 350)

    # Escreve o Placar na Tela
    texto = fonte.render(f"Pontos: {pontos}", True, (255, 255, 255))
    tela.blit(texto, (10, 10))

    pygame.display.update()
    pygame.time.Clock().tick(60)

