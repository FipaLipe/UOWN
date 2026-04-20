# Example file showing a basic pygame "game loop"
import pygame
import random
import math
import leitor
import json

# ser = leitor.abrir_porta()

highscores = {}


def novo_highscores():
    data = {}

    with open('highscores.json', 'r') as file:
        data = json.load(file)

    return data


highscores = novo_highscores()

# pygame setup
pygame.init()
scale_factor = 4
width = 320
height = 180
screen = pygame.display.set_mode((width * scale_factor, height * scale_factor))

pygame.mouse.set_visible(False)
clock = pygame.time.Clock()
running = True
game_over = False

mira_img = pygame.image.load("sprites/mira.png").convert_alpha()
duracao_tiro = 0
duracao_hit = 0

bg_img = pygame.image.load("sprites/bg_01.png")

asteroids_img = [pygame.image.load(
    f"sprites/asteroid_{i}.png") for i in range(3)]

explosao_img = [pygame.image.load(
    f"sprites/explosao_{i}.png") for i in range(17)]
for exp in explosao_img:
    exp = pygame.transform.scale(exp, (36, 36))

font = pygame.font.Font('Monocraft.otf', 24)
font_big = pygame.font.Font('Monocraft.otf', 64)

obstaculos = []
tempo_spawn_max = 100
tempo_spawn = tempo_spawn_max

stars = []
tempo_spawn_star = 2

explosoes = []

score = 0
vidas = 3

coracao_img = pygame.image.load("sprites/coracao.png")

laser_fx = pygame.mixer.Sound("sounds/laserShoot.wav")
fahhhhhhhhhhhhhh_fx = pygame.mixer.Sound("sounds/fahhhhhhhhhhhhhh.mp3")
explosion_fx = pygame.mixer.Sound("sounds/explosion.wav")
uh_fx = pygame.mixer.Sound("sounds/uh.mp3")

quebrado_1 = pygame.image.load("sprites/quebrado_1.png")
quebrado_2 = pygame.image.load("sprites/quebrado_2.png")

canvas = pygame.Surface((width, height))
quebrado = pygame.Surface((width, height))
quebrado.set_alpha(128)
ui = pygame.Surface((width * scale_factor, height * scale_factor))

mouse_pos = (width / 2, height / 2)
list_mouse_pos = [
    (width / 2, height / 2),
    (width / 2, height / 2),
    (width / 2, height / 2),
    (width / 2, height / 2),
    (width / 2, height / 2),
    (width / 2, height / 2),
    (width / 2, height / 2),
]
valores = {
    'x': 0,
    'y': 0,
    'z': 0,
    'botao': 1
}

user_input = ""
writing = False

while running:
    mouse_pos = (pygame.mouse.get_pos()[
                 0] / scale_factor, pygame.mouse.get_pos()[1] / scale_factor)

    # if timer_pos <= 0:
    #     valores = leitor.matematica_foda(leitor.lendo_portas(ser))
    #     print(valores)
    #     timer_pos = 10
    # else:
    #     timer_pos -= 1

    atirou = False
    hit = False
    # valores = leitor.matematica_foda(leitor.lendo_portas(ser))

    # if valores['botao'] == 0:
    #     if duracao_tiro <= 0:
    #             duracao_tiro = 8
    #             atirou = True
    #             laser_fx.play()

    # poll for events
    # pygame.QUIT event means the user clicked X to close your window

    events = pygame.event.get()

    for event in events:
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if duracao_tiro <= 0:
                    duracao_tiro = 8
                    atirou = True
                    laser_fx.play()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                obstaculos = []
                tempo_spawn_max = 100
                tempo_spawn = tempo_spawn_max

                stars = []
                tempo_spawn_star = 2

                explosoes = []

                score = 0
                vidas = 3

                game_over = False

    # RENDER YOUR GAME HERE
    canvas.fill("white")

    # new_mouse_pos = ((valores['y'] * width/2 * 1.5) + width/2, (-valores['x'] * height/2 * 3) + height/2)

    # list_mouse_pos.pop(0)
    # list_mouse_pos.append(new_mouse_pos)

    # mouse_pos_x = 0
    # mouse_pos_y = 0
    # for m_pos in list_mouse_pos:
    #     mouse_pos_x += m_pos[0]
    #     mouse_pos_y += m_pos[1]

    # mouse_pos = (mouse_pos_x / len(list_mouse_pos), mouse_pos_y / len(list_mouse_pos))

    bg_rect = bg_img.get_rect()
    bg_rect.center = (width/2, height/2)
    canvas.blit(bg_img, bg_rect)

    stars_to_remove = []
    for i, star in enumerate(stars):
        tamanho = 1
        star_rect = pygame.Rect(star[0], star[1], tamanho, tamanho)
        star_rect.center = (star[0], star[1])

        star[0] += ((star[0] - width/2) * 0.03) + 0.01
        star[1] += ((star[1] - height/2) * 0.03) + 0.01

        if star[0] >= width or star[0] <= 0 or star[1] <= 0 or star[1] >= height:
            stars_to_remove.append(star)
        elif atirou and star_rect.collidepoint(mouse_pos):
            stars_to_remove.append(star)

        pygame.draw.rect(canvas, (250, 250, 240), star_rect)

    if tempo_spawn <= 0:
        obstaculos.append([
            random.randint(40, width-40),
            random.randint(40, height-40),
            random.randint(200, 300),
            random.randint(0, 2),
            random.randint(30, 40),
            random.randint(0, 360),
        ])
        tempo_spawn = random.randint(tempo_spawn_max-50, tempo_spawn_max+50)

        tempo_spawn_max = max(tempo_spawn_max-1, 70)
    else:
        tempo_spawn -= 1

    if tempo_spawn_star <= 0:
        stars.append([
            random.randint(0, width),
            random.randint(0, height),
        ])
        tempo_spawn_star = random.randint(0, 2)
    else:
        tempo_spawn_star -= 1

    obs_to_remove = []

    obstaculos.sort(key=lambda x: x[2], reverse=True)

    for i, obs in enumerate(obstaculos):
        tamanho = obs[4]*obs[4] / obs[2]
        obs_img = asteroids_img[obs[3]]
        try:
            obs_img = pygame.transform.scale(
                obs_img, (max(tamanho, 0), max(tamanho, 0)))
        except:
            pass

        obs_img = pygame.transform.rotate(obs_img, obs[5])
        obs_rect = obs_img.get_rect()
        obs_rect.center = (obs[0], obs[1])

        obstaculos[i][0] += (obs[0]-(width/2)) * 0.0002
        obstaculos[i][1] += (obs[1]-(height/2)) * 0.0002
        obstaculos[i][2] -= 0.6

        if obstaculos[i][2] <= 5:
            obs_to_remove.append(obs)
            if not game_over:
                vidas -= 1
                hit = True
                duracao_hit = 10
                uh_fx.play()
                if vidas <= 0:
                    game_over = True
                    writing = True
                    fahhhhhhhhhhhhhh_fx.play()

        elif atirou and obs_rect.collidepoint(mouse_pos):
            explosion_fx.play()
            obs_to_remove.append(obs)
            explosoes.append([(obs_rect.x, obs_rect.y), 0, obs_rect.width+40])
            score += 1

        canvas.blit(obs_img, obs_rect)

    for i, exp in enumerate(explosoes):
        if exp[1] > 16:
            explosoes.remove(exp)
        else:
            exp_img = explosao_img[exp[1]]
            exp_img = pygame.transform.scale(exp_img, (exp[2], exp[2]))
            exp_rect = exp_img.get_rect()
            exp_rect.center = (exp[0][0]+10, exp[0][1]+5)

            canvas.blit(exp_img, exp_rect)
            explosoes[i][1] += 1

    if duracao_tiro > 0:
        mira_img_scaled = pygame.transform.scale_by(
            mira_img, 1 - duracao_tiro/50)
        duracao_tiro -= 1
    else:
        mira_img_scaled = mira_img

    mira_rect = mira_img_scaled.get_rect()
    mira_rect.center = mouse_pos

    canvas.blit(mira_img_scaled, mira_rect)

    for obs in obs_to_remove:
        obstaculos.remove(obs)

    for star in stars_to_remove:
        stars.remove(star)

    quebrado_rect = quebrado_1.get_rect()
    quebrado_rect.center = (width/2, height/2)

    quebrado.fill((0, 0, 0, 0))

    if vidas == 2:
        quebrado.blit(quebrado_1, quebrado_rect, )
    elif vidas == 1:
        quebrado.blit(quebrado_2, quebrado_rect)

    canvas.blit(quebrado, (0, 0))

    # Upscale to window size (e.g., 1280x720)
    scaled_surface = pygame.transform.scale(canvas, (1280, 720))

    ui.blit(scaled_surface, (0, 0))

    if duracao_hit > 0 and duracao_hit % 2 == 0:
        ui.fill((250, 20, 20))

    if game_over:
        ui.fill((24, 0, 43))

        text_perdeu = font_big.render(f"Você perdeu!", True, (255, 255, 255))
        text_perdeu_rect = text_perdeu.get_rect()
        text_perdeu_rect.center = (
            width*scale_factor/2, height*scale_factor/2 - 20)
        ui.blit(text_perdeu, text_perdeu_rect)

        text_score = font.render(f"pontos: {score}", True, (255, 255, 255))
        text_score_rect = text_score.get_rect()
        text_score_rect.center = (
            width*scale_factor/2, height*scale_factor/2 + 30)
        ui.blit(text_score, text_score_rect)

        highscores_txt = '\n'.join(
            [f"{k}: {v}" for k, v in sorted(
                highscores.items(), key=lambda item: item[1], reverse=True)[:10]]
        )
        text_highscores = font.render(highscores_txt, True, (255, 255, 255))
        ui.blit(text_highscores, (10, 30))

        if writing:
            rect_text = pygame.Rect(0, 0, 300, 50)
            rect_text.center = (width*scale_factor/2,
                                (height*scale_factor/2)+300)

            pygame.draw.rect(ui, (250, 240, 250), rect_text)

            user_text = font.render(user_input, True, (24, 0, 43))
            user_text_rect = user_text.get_rect()
            user_text_rect.center = (
                width*scale_factor/2, (height*scale_factor/2)+300)
            ui.blit(user_text, user_text_rect)

            display_text = font.render(
                "Insira seu nome:", True, (255, 255, 255))
            display_text_rect = display_text.get_rect()
            display_text_rect.center = (
                width*scale_factor/2, (height*scale_factor/2)+260)
            ui.blit(display_text, display_text_rect)

            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        if user_input in highscores.keys():
                            highscores[user_input] = max(
                                highscores[user_input], score)
                        else:
                            highscores[user_input] = score

                        with open("highscores.json", "w") as file:
                            json.dump(highscores, file, indent=4)

                        user_input = ""
                        writing = False
                    elif event.key == pygame.K_BACKSPACE:
                        user_input = user_input[:-1]  # Delete
                    else:
                        user_input += event.unicode
    else:
        text_score = font.render(f"pontos: {score}", True, (255, 255, 255))
        ui.blit(text_score, (10, 10))

    coracao_escala_1 = coracao_img.get_rect()
    coracao_escala_1.center = (width*scale_factor - 20, 20)

    coracao_escala_2 = coracao_img.get_rect()
    coracao_escala_2.center = (width*scale_factor - 52, 20)

    coracao_escala_3 = coracao_img.get_rect()
    coracao_escala_3.center = (width*scale_factor - 84, 20)

    if vidas >= 1:
        ui.blit(coracao_img, coracao_escala_1)
    if vidas >= 2:
        ui.blit(coracao_img, coracao_escala_2)
    if vidas >= 3:
        ui.blit(coracao_img, coracao_escala_3)

    # flip() the display to put your work on screen

    if duracao_tiro > 0:
        off_x = random.randint(-duracao_tiro, duracao_tiro)
        off_y = random.randint(-duracao_tiro, duracao_tiro)
    elif duracao_hit > 0:
        off_x = random.randint(-duracao_hit, duracao_hit)
        off_y = random.randint(-duracao_hit, duracao_hit)
    else:
        off_x = 0
        off_y = 0

    duracao_hit = max(duracao_hit - 1, 0)

    screen.blit(ui, (off_x, off_y))
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60
