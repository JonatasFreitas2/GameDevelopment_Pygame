import pygame
import random

#inicializar a biblioteca e configurar o tamonho da nossa tela
pygame.init()

#Configuração da janela
LARGURA_TELA = 800
ALTURA_TELA = 600

tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Pong!")

#Cores
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)

# --- NOVO: Fontes ---
fonte_pontos = pygame.font.Font(None, 74) # Fonte padrão, tamanho 74
fonte_vencedor = pygame.font.Font(None, 80)

#Constantes do jogo
LARGURA_RAQUETE = 15
ALTURA_RAQUETE = 100
VELOCIDADE_RAQUETE = 6
PONTOS_PARA_VENCER = 5

RAIO_BOLA = 10
VELOCIDADE_BOLA_X = 2
VELOCIDADE_BOLA_Y = 2

# --- NOVO: Variáveis do Jogo ---
pontos_1 = 0
pontos_2 = 0

# --- NOVO ---
vencedor = None # Começa sem vencedor

#Classes do jogo
class Raquete:
    def __init__(self, x, y):
        #O 'rect' armazena a posição (x, y) e o tamanho
        self.rect = pygame.Rect(x, y, LARGURA_RAQUETE, ALTURA_RAQUETE)
        
    #Método utilizado para desenhar a raquete
    def desenhar(self, tela):
        pygame.draw.rect(tela, BRANCO, self.rect)
        
    def mover(self, tecla_cima, tecla_baixo):
        #captura um dicionario de todas as teclas que estão pressionadas
        teclas = pygame.key.get_pressed()
        
        #verificar se a tecla foi precionada
        if teclas[tecla_cima] and self.rect.top > 0:
            self.rect.y -= VELOCIDADE_RAQUETE
            
        if teclas[tecla_baixo] and self.rect.bottom < ALTURA_TELA:
            self.rect.y += VELOCIDADE_RAQUETE
            
class Bola:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x - RAIO_BOLA, y - RAIO_BOLA, RAIO_BOLA * 2, RAIO_BOLA *2)
        
        #Velocidade/direção para X e Y
        self.vel_x = VELOCIDADE_BOLA_X * random.choice((1, -1))
        self.vel_y = VELOCIDADE_BOLA_Y * random.choice((1, -1))
        
    def desenhar(self, tela):
        pygame.draw.ellipse(tela, BRANCO, self.rect) #Desenhado um circulo
        
    def mover(self):
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
        
    def verificar_colisao(self, raquete1, raquete2):
        #Verificação da colisao com as paredes
        
        if self.rect.top <= 0 or self.rect.bottom >= ALTURA_TELA:
            self.vel_y *= -1 #Inverter a direção da variavel minha_bola
            
            #colisão com as raquetes
        if self.rect.colliderect(raquete1) or self.rect.colliderect(raquete2):
            self.vel_x *= -1 #Inverte a direção do x 
            self.vel_x *= 1.05 # Aumenta a velocidade em 5%
            
            
    def resetar(self):
        #Mover a bola de volta para o centro
        self.rect.x = LARGURA_TELA / 2 - RAIO_BOLA
        self.rect.y = ALTURA_TELA / 2 - RAIO_BOLA
        
        self.vel_x *= -1
        self.vel_y = VELOCIDADE_BOLA_Y * random.choice((1, -1))
        
        pygame.time.delay(500) #0.5 seg
        
#Criando a raquete 01 a partir da classe raquete
#Posição: 10 pixels a esquerda e centralizada na altura
raquete1 = Raquete(10, ALTURA_TELA / 2 - ALTURA_RAQUETE / 2)
raquete2 = Raquete(LARGURA_TELA - LARGURA_RAQUETE - 10, ALTURA_TELA / 2 - ALTURA_RAQUETE / 2)

minha_bola = Bola(LARGURA_TELA / 2, ALTURA_TELA / 2)

#Criar o fluxo principal

relogio = pygame.time.Clock()
rodando = True


while rodando:
    #-----1.Eventos -----
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
            
    #------2. Tela ---------
    #Criação da tela (preto)
    tela.fill(PRETO)
    
    #-------2.1 primeira raquete--------
    raquete1.desenhar(tela)
    raquete2.desenhar(tela)
    minha_bola.desenhar(tela)
    
  # --- 5. Desenho ---
    tela.fill(PRETO)
    # Desenha a linha central
    pygame.draw.aaline(tela, BRANCO, (LARGURA_TELA/2, 0), (LARGURA_TELA/2, ALTURA_TELA))

    # --- NOVO: Lógica de Desenho ---
    if vencedor:
        # Se tem um vencedor, mostra a mensagem de vitória
        texto = fonte_vencedor.render(f"{vencedor} VENCEU!", True, BRANCO)
        tela.blit(texto, (LARGURA_TELA/2 - texto.get_width()/2, ALTURA_TELA/2 - texto.get_height()/2))
    else:
        # Se o jogo está rolando, desenha o jogo
        raquete1.desenhar(tela)
        raquete2.desenhar(tela)
        minha_bola.desenhar(tela)

        # Desenha a pontuação
        texto_p1 = fonte_pontos.render(str(pontos_1), True, BRANCO)
        tela.blit(texto_p1, (LARGURA_TELA/4, 20))
        texto_p2 = fonte_pontos.render(str(pontos_2), True, BRANCO)
        tela.blit(texto_p2, (LARGURA_TELA * 3/4 - texto_p2.get_width(), 20))
    # --- Fim da Modificação ---

    # --- NOVO: Desenhar Placar ---
    # Linha central
    pygame.draw.aaline(tela, BRANCO, (LARGURA_TELA/2, 0), (LARGURA_TELA/2, ALTURA_TELA))

    # Placar Jogador 1 (esquerda)
    texto_p1 = fonte_pontos.render(str(pontos_1), True, BRANCO)
    tela.blit(texto_p1, (LARGURA_TELA/4, 20))

    # Placar Jogador 2 (direita)
    texto_p2 = fonte_pontos.render(str(pontos_2), True, BRANCO)
    tela.blit(texto_p2, (LARGURA_TELA * 3/4 - texto_p2.get_width(), 20))
    
    #------3. Atualização da tela---------
    pygame.display.flip()
    relogio.tick(60)
    
    #------4. movendo a raquete ---------
    raquete1.mover(pygame.K_w, pygame.K_s)
    raquete2.mover(pygame.K_UP, pygame.K_DOWN)
    minha_bola.mover()
    
    #-------Verificar colisoes-------
    minha_bola.verificar_colisao(raquete1.rect, raquete2.rect)
           
  # --- NOVO: Checa se o jogo deve rodar ---
    if not vencedor:
        # (Indente todo o bloco abaixo para ficar dentro do 'if')
        raquete1.mover(pygame.K_w, pygame.K_s)
        raquete2.mover(pygame.K_UP, pygame.K_DOWN)
        minha_bola.mover()
        minha_bola.verificar_colisao(raquete1.rect, raquete2.rect)

        # Lógica de Pontuação
        if minha_bola.rect.left < 0:
            pontos_2 += 1
            minha_bola.resetar()
        if minha_bola.rect.right > LARGURA_TELA:
            pontos_1 += 1
            minha_bola.resetar()

        # --- NOVO: Lógica de Vitória ---
        if pontos_1 >= PONTOS_PARA_VENCER:
            vencedor = "Jogador 1"
        if pontos_2 >= PONTOS_PARA_VENCER:
            vencedor = "Jogador 2"
            
    else:
        
    
pygame.quit()