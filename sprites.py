import pygame
from pygame.locals import *
from sys import exit

# inicializa o pygame
pygame.init()

# cor branca (rgb)
branco = (255, 255, 255)

# tamanho da tela
largura, altura = 640, 480

# cria a janela
tela = pygame.display.set_mode((largura, altura))

# classe do cachorro (sprite)
class shadowdog(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        
        # carrega a imagem com todos os frames
        self.folha = pygame.image.load('shadow_dog.png')
        
        # lista que vai guardar os sprites
        self.sprites = []
        
        # tamanho de cada frame dentro da imagem
        self.largura_frame = 573 
        self.altura_frame = 523
        
        # controle da animação
        self.atual = 0
        self.animar = False
        self.linha_atual = 0

        # aqui eu vou guardar todas as animações separadas por linha
        self.todas_animacoes = []
        
        # percorre as linhas da imagem (cada linha é uma animação diferente)
        for linha in range(10):
            lista_frames = []
            
            # percorre as colunas (frames da animação)
            for coluna in range(12):
                try:
                    # recorta um pedaço da imagem (um frame)
                    recorte = self.folha.subsurface(
                        (coluna * self.largura_frame, linha * self.altura_frame),
                        (self.largura_frame, self.altura_frame)
                    )
                    
                    # diminui o tamanho do frame
                    recorte = pygame.transform.scale(recorte, (128, 128))
                    
                    # adiciona na lista de frames
                    lista_frames.append(recorte)
                
                except ValueError:
                    # se der erro é porque não tem mais frames nessa linha
                    break
            
            # adiciona a animação completa (linha)
            self.todas_animacoes.append(lista_frames)

        # começa mostrando o primeiro frame
        self.image = self.todas_animacoes[0][0]
        
        # define o retângulo do sprite (posição e tamanho)
        self.rect = self.image.get_rect()
        self.rect.topleft = 100, 100

    # função pra trocar a animação
    def acao(self, num_linha):
        self.linha_atual = num_linha # escolhe a animação
        self.atual = 0 # volta pro começo
        self.animar = True # ativa a animação

    # atualiza o sprite
    def update(self):
        if self.animar:
            # aumenta o frame aos poucos (deixa mais suave)
            self.atual += 0.25
            
            frames_da_linha = self.todas_animacoes[self.linha_atual]
            
            # se chegou no final da animação
            if self.atual >= len(frames_da_linha):
                self.atual = 0
                self.animar = False
            
            # muda a imagem atual
            self.image = frames_da_linha[int(self.atual)]

# cria o cachorro
dog = shadowdog()

# grupo de sprites
todas_as_sprites = pygame.sprite.Group()
todas_as_sprites.add(dog)

# controla o fps
relogio = pygame.time.Clock()

# loop principal do jogo
while True:
    relogio.tick(60)  # 60 fps
    
    # pinta o fundo de branco
    tela.fill(branco)
    
    # verifica eventos
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
        
        # quando uma tecla é pressionada
        if event.type == KEYDOWN:
            if event.key == K_0: dog.acao(0) # parar
            if event.key == K_1: dog.acao(1) # pular
            if event.key == K_2: dog.acao(2) # cair
            if event.key == K_3: dog.acao(3) # correr
            if event.key == K_4: dog.acao(4) # girar a bola
            if event.key == K_5: dog.acao(5) # sentar
            if event.key == K_6: dog.acao(6) # rolar
            if event.key == K_7: dog.acao(7) # morder
            if event.key == K_8: dog.acao(8) # ko
            if event.key == K_9: dog.acao(9) # atingir

    # atualiza os sprites
    todas_as_sprites.update()
    
    # desenha na tela
    todas_as_sprites.draw(tela)
    
    # atualiza a tela
    pygame.display.flip()