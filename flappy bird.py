import pygame
from random import randint
import winsound

pygame.init()
pygame.mixer.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TICK = 3
tick = TICK

TUBE_WIDTH = 75
TUBEx_SPACE = 150
TUBEy_SPACE = 150
BORDER = 10
HEAD_HEIGHT = 30 
GRAVITY = 0.11
gravity = GRAVITY
velocity = 0

WHITE = (255, 255, 255)
WGREEN = (100, 255, 100)
GREEN = (50, 200, 50)
NGREEN = (25, 150, 25)
DGREEN = (0, 100, 0)
BLACK = (0,0,0)
RED = (255,0,0)

start = False

BIRD_X = 100
bird_y = 250

#setting for HUST logo
birdsizex = 50
birdsizey = 70

# setting for bird/red rectangle
#birdsizex = 60
#birdsizey = 50

hitable=True

score = 0
font = pygame.font.SysFont('sans', 20)
font2 = pygame.font.SysFont('sans', 50)

tube1_x = SCREEN_WIDTH
tube2_x = SCREEN_WIDTH + TUBEx_SPACE + TUBE_WIDTH
tube3_x = SCREEN_WIDTH + 2*TUBEx_SPACE + 2*TUBE_WIDTH
tube1_height = randint(100,225)
tube2_height = randint(100,225)
tube3_height = randint(100,225)

pausing = False

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
background = pygame.image.load("background.png")
birds_image = pygame.image.load("yellowbird-midflap.png")
birds_image = pygame.transform.scale(birds_image, (birdsizex, birdsizey))
birdu_image = pygame.image.load("yellowbird-upflap.png")
birdu_image = pygame.transform.scale(birdu_image, (birdsizex, birdsizey))
birdd_image = pygame.image.load("yellowbird-downflap.png")
birdd_image = pygame.transform.scale(birdd_image, (birdsizex, birdsizey))
logo = pygame.image.load("logo.png")
logo = pygame.transform.scale(logo, (birdsizex, birdsizey))
base = pygame.image.load("base.png")
base = pygame.transform.scale(base, (SCREEN_WIDTH, 150))
message = pygame.image.load("message.png")
message = pygame.transform.scale(message, (2/3*SCREEN_WIDTH, SCREEN_HEIGHT))

pygame.display.set_caption('Flappy Bird')
running = True

clock = pygame.time.Clock()

hit = pygame.mixer.Sound("hit.wav")
point = pygame.mixer.Sound("point.wav")
fly = pygame.mixer.Sound("flappy_whoosh-43099.wav")



while running :
	clock.tick(120)
	screen.fill(WHITE)
	screen.blit(background, (0,0))
#upper tube
	utube1 = pygame.draw.rect(screen,BLACK, (tube1_x, 0, TUBE_WIDTH, tube1_height))
	utube2 = pygame.draw.rect(screen,BLACK, (tube2_x, 0, TUBE_WIDTH, tube2_height))
	utube3 = pygame.draw.rect(screen,BLACK, (tube3_x, 0, TUBE_WIDTH, tube3_height))

	pygame.draw.rect(screen,WHITE, (tube1_x+BORDER, 0, TUBE_WIDTH-2*BORDER, tube1_height-BORDER))
	pygame.draw.rect(screen,WHITE, (tube2_x+BORDER, 0, TUBE_WIDTH-2*BORDER, tube2_height-BORDER))
	pygame.draw.rect(screen,WHITE, (tube3_x+BORDER, 0, TUBE_WIDTH-2*BORDER, tube3_height-BORDER))

	pygame.draw.rect(screen,WGREEN, (tube1_x+BORDER, 0, 23/24*(TUBE_WIDTH-2*BORDER), tube1_height-BORDER))
	pygame.draw.rect(screen,WGREEN, (tube2_x+BORDER, 0, 23/24*(TUBE_WIDTH-2*BORDER), tube2_height-BORDER))
	pygame.draw.rect(screen,WGREEN, (tube3_x+BORDER, 0, 23/24*(TUBE_WIDTH-2*BORDER), tube3_height-BORDER))

	pygame.draw.rect(screen,GREEN, (tube1_x+BORDER, 0, 5/6*(TUBE_WIDTH-2*BORDER), tube1_height-BORDER))
	pygame.draw.rect(screen,GREEN, (tube2_x+BORDER, 0, 5/6*(TUBE_WIDTH-2*BORDER), tube2_height-BORDER))
	pygame.draw.rect(screen,GREEN, (tube3_x+BORDER, 0, 5/6*(TUBE_WIDTH-2*BORDER), tube3_height-BORDER))

	pygame.draw.rect(screen,NGREEN, (tube1_x+BORDER, 0, 1/2*(TUBE_WIDTH-2*BORDER), tube1_height-BORDER))
	pygame.draw.rect(screen,NGREEN, (tube2_x+BORDER, 0, 1/2*(TUBE_WIDTH-2*BORDER), tube2_height-BORDER))
	pygame.draw.rect(screen,NGREEN, (tube3_x+BORDER, 0, 1/2*(TUBE_WIDTH-2*BORDER), tube3_height-BORDER))

	pygame.draw.rect(screen,DGREEN, (tube1_x+BORDER, 0, 1/5*(TUBE_WIDTH-2*BORDER), tube1_height-BORDER))
	pygame.draw.rect(screen,DGREEN, (tube2_x+BORDER, 0, 1/5*(TUBE_WIDTH-2*BORDER), tube2_height-BORDER))
	pygame.draw.rect(screen,DGREEN, (tube3_x+BORDER, 0, 1/5*(TUBE_WIDTH-2*BORDER), tube3_height-BORDER))

#upper tube head
	utube1h = pygame.draw.rect(screen,BLACK, (tube1_x-BORDER,tube1_height-HEAD_HEIGHT, TUBE_WIDTH+2*BORDER, HEAD_HEIGHT+2*BORDER ))
	utube2h = pygame.draw.rect(screen,BLACK, (tube2_x-BORDER,tube2_height-HEAD_HEIGHT, TUBE_WIDTH+2*BORDER, HEAD_HEIGHT+2*BORDER ))
	utube3h = pygame.draw.rect(screen,BLACK, (tube3_x-BORDER,tube3_height-HEAD_HEIGHT, TUBE_WIDTH+2*BORDER, HEAD_HEIGHT+2*BORDER ))

	pygame.draw.rect(screen,WHITE, (tube1_x,tube1_height-HEAD_HEIGHT+BORDER, TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,WHITE, (tube2_x,tube2_height-HEAD_HEIGHT+BORDER, TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,WHITE, (tube3_x,tube3_height-HEAD_HEIGHT+BORDER, TUBE_WIDTH, HEAD_HEIGHT))

	pygame.draw.rect(screen,WGREEN, (tube1_x,tube1_height-HEAD_HEIGHT+BORDER, 23/24*TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,WGREEN, (tube2_x,tube2_height-HEAD_HEIGHT+BORDER, 23/24*TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,WGREEN, (tube3_x,tube3_height-HEAD_HEIGHT+BORDER, 23/24*TUBE_WIDTH, HEAD_HEIGHT))

	pygame.draw.rect(screen,GREEN, (tube1_x,tube1_height-HEAD_HEIGHT+BORDER, 5/6*TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,GREEN, (tube2_x,tube2_height-HEAD_HEIGHT+BORDER, 5/6*TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,GREEN, (tube3_x,tube3_height-HEAD_HEIGHT+BORDER, 5/6*TUBE_WIDTH, HEAD_HEIGHT))

	pygame.draw.rect(screen,NGREEN, (tube1_x,tube1_height-HEAD_HEIGHT+BORDER, 1/2*TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,NGREEN, (tube2_x,tube2_height-HEAD_HEIGHT+BORDER, 1/2*TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,NGREEN, (tube3_x,tube3_height-HEAD_HEIGHT+BORDER, 1/2*TUBE_WIDTH, HEAD_HEIGHT))

	pygame.draw.rect(screen,DGREEN, (tube1_x,tube1_height-HEAD_HEIGHT+BORDER, 1/5*TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,DGREEN, (tube2_x,tube2_height-HEAD_HEIGHT+BORDER, 1/5*TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,DGREEN, (tube3_x,tube3_height-HEAD_HEIGHT+BORDER, 1/5*TUBE_WIDTH, HEAD_HEIGHT))
#lower tube
	ltube1 = pygame.draw.rect(screen,BLACK, (tube1_x, tube1_height+TUBEy_SPACE, TUBE_WIDTH, SCREEN_HEIGHT-tube1_height))
	ltube2 = pygame.draw.rect(screen,BLACK, (tube2_x, tube2_height+TUBEy_SPACE, TUBE_WIDTH, SCREEN_HEIGHT-tube2_height))
	ltube3 = pygame.draw.rect(screen,BLACK, (tube3_x, tube3_height+TUBEy_SPACE, TUBE_WIDTH, SCREEN_HEIGHT-tube3_height))

	pygame.draw.rect(screen,WHITE, (tube1_x+BORDER, tube1_height+TUBEy_SPACE+BORDER, (TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube1_height-2*BORDER))
	pygame.draw.rect(screen,WHITE, (tube2_x+BORDER, tube2_height+TUBEy_SPACE+BORDER, (TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube2_height-2*BORDER))
	pygame.draw.rect(screen,WHITE, (tube3_x+BORDER, tube3_height+TUBEy_SPACE+BORDER, (TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube3_height-2*BORDER))

	pygame.draw.rect(screen,WGREEN, (tube1_x+BORDER, tube1_height+TUBEy_SPACE+BORDER, 23/24*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube1_height-2*BORDER))
	pygame.draw.rect(screen,WGREEN, (tube2_x+BORDER, tube2_height+TUBEy_SPACE+BORDER, 23/24*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube2_height-2*BORDER))
	pygame.draw.rect(screen,WGREEN, (tube3_x+BORDER, tube3_height+TUBEy_SPACE+BORDER, 23/24*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube3_height-2*BORDER))

	pygame.draw.rect(screen,GREEN, (tube1_x+BORDER, tube1_height+TUBEy_SPACE+BORDER, 5/6*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube1_height-2*BORDER))
	pygame.draw.rect(screen,GREEN, (tube2_x+BORDER, tube2_height+TUBEy_SPACE+BORDER, 5/6*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube2_height-2*BORDER))
	pygame.draw.rect(screen,GREEN, (tube3_x+BORDER, tube3_height+TUBEy_SPACE+BORDER, 5/6*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube3_height-2*BORDER))

	pygame.draw.rect(screen,NGREEN, (tube1_x+BORDER, tube1_height+TUBEy_SPACE+BORDER, 1/2*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube1_height-2*BORDER))
	pygame.draw.rect(screen,NGREEN, (tube2_x+BORDER, tube2_height+TUBEy_SPACE+BORDER, 1/2*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube2_height-2*BORDER))
	pygame.draw.rect(screen,NGREEN, (tube3_x+BORDER, tube3_height+TUBEy_SPACE+BORDER, 1/2*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube3_height-2*BORDER))

	pygame.draw.rect(screen,DGREEN, (tube1_x+BORDER, tube1_height+TUBEy_SPACE+BORDER, 1/5*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube1_height-2*BORDER))
	pygame.draw.rect(screen,DGREEN, (tube2_x+BORDER, tube2_height+TUBEy_SPACE+BORDER, 1/5*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube2_height-2*BORDER))
	pygame.draw.rect(screen,DGREEN, (tube3_x+BORDER, tube3_height+TUBEy_SPACE+BORDER, 1/5*(TUBE_WIDTH-2*BORDER), SCREEN_HEIGHT-tube3_height-2*BORDER))

#lower tube head
	ltube1h = pygame.draw.rect(screen,BLACK, (tube1_x-BORDER, tube1_height+TUBEy_SPACE, TUBE_WIDTH+2*BORDER, HEAD_HEIGHT+2*BORDER))
	ltube2h = pygame.draw.rect(screen,BLACK, (tube2_x-BORDER, tube2_height+TUBEy_SPACE, TUBE_WIDTH+2*BORDER, HEAD_HEIGHT+2*BORDER))
	ltube3h = pygame.draw.rect(screen,BLACK, (tube3_x-BORDER, tube3_height+TUBEy_SPACE, TUBE_WIDTH+2*BORDER, HEAD_HEIGHT+2*BORDER))

	pygame.draw.rect(screen,WHITE, (tube1_x, tube1_height+TUBEy_SPACE+BORDER, TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,WHITE, (tube2_x, tube2_height+TUBEy_SPACE+BORDER, TUBE_WIDTH, HEAD_HEIGHT))
	pygame.draw.rect(screen,WHITE, (tube3_x, tube3_height+TUBEy_SPACE+BORDER, TUBE_WIDTH, HEAD_HEIGHT))

	pygame.draw.rect(screen,WGREEN, (tube1_x, tube1_height+TUBEy_SPACE+BORDER, 23/24*(TUBE_WIDTH), HEAD_HEIGHT))
	pygame.draw.rect(screen,WGREEN, (tube2_x, tube2_height+TUBEy_SPACE+BORDER, 23/24*(TUBE_WIDTH), HEAD_HEIGHT))
	pygame.draw.rect(screen,WGREEN, (tube3_x, tube3_height+TUBEy_SPACE+BORDER, 23/24*(TUBE_WIDTH), HEAD_HEIGHT))

	pygame.draw.rect(screen,GREEN, (tube1_x, tube1_height+TUBEy_SPACE+BORDER, 5/6*(TUBE_WIDTH), HEAD_HEIGHT))
	pygame.draw.rect(screen,GREEN, (tube2_x, tube2_height+TUBEy_SPACE+BORDER, 5/6*(TUBE_WIDTH), HEAD_HEIGHT))
	pygame.draw.rect(screen,GREEN, (tube3_x, tube3_height+TUBEy_SPACE+BORDER, 5/6*(TUBE_WIDTH), HEAD_HEIGHT))

	pygame.draw.rect(screen,NGREEN, (tube1_x, tube1_height+TUBEy_SPACE+BORDER, 1/2*(TUBE_WIDTH), HEAD_HEIGHT))
	pygame.draw.rect(screen,NGREEN, (tube2_x, tube2_height+TUBEy_SPACE+BORDER, 1/2*(TUBE_WIDTH), HEAD_HEIGHT))
	pygame.draw.rect(screen,NGREEN, (tube3_x, tube3_height+TUBEy_SPACE+BORDER, 1/2*(TUBE_WIDTH), HEAD_HEIGHT))

	pygame.draw.rect(screen,DGREEN, (tube1_x, tube1_height+TUBEy_SPACE+BORDER, 1/5*(TUBE_WIDTH), HEAD_HEIGHT))
	pygame.draw.rect(screen,DGREEN, (tube2_x, tube2_height+TUBEy_SPACE+BORDER, 1/5*(TUBE_WIDTH), HEAD_HEIGHT))
	pygame.draw.rect(screen,DGREEN, (tube3_x, tube3_height+TUBEy_SPACE+BORDER, 1/5*(TUBE_WIDTH), HEAD_HEIGHT))

#object
	bird_y+=velocity
	#logo hust
	bird = screen.blit(logo, (BIRD_X, bird_y))
	# red rectangle
	#bird = pygame.draw.rect(screen,RED, (BIRD_X, bird_y, birdsize, birdsize))
	# the bird
	#if velocity>0 : bird = screen.blit(birdd_image,(BIRD_X, bird_y))
	#elif velocity<0 : bird = screen.blit(birdu_image,(BIRD_X, bird_y))
	#elif velocity==0 : bird = screen.blit(birds_image,(BIRD_X, bird_y))


	basebarrier = screen.blit(base, (0,450))
#background running
	tube1_x-=tick
	tube2_x-=tick
	tube3_x-=tick

	if tube1_x+2*BORDER+TUBE_WIDTH == BIRD_X : score +=1; point.play()
	if tube2_x+2*BORDER+TUBE_WIDTH == BIRD_X : score +=1; point.play()
	if tube3_x+2*BORDER+TUBE_WIDTH == BIRD_X : score +=1; point.play()

	score_txt = font.render("Score : " + str(score), True, BLACK)
	pygame.draw.rect(screen,BLACK,(265,0,100,45))
	pygame.draw.rect(screen,WHITE,(270,0,90,40))
	screen.blit(score_txt, (280,5))

	velocity+=gravity

	for tube in [utube1, utube2, utube3, utube1h, utube2h, utube3h, ltube1, ltube2, ltube3, ltube1h, ltube2h, ltube3h, basebarrier] :
		if pygame.Rect.colliderect(bird, tube) :
			pausing = True
			if hitable == True : 
				hit.play()
				hitable=False
			tick=0
			velocity=0
			pygame.draw.rect(screen,BLACK, (0, 175-BORDER, SCREEN_WIDTH, 250+2*BORDER))
			pygame.draw.rect(screen,WHITE, (0, 175, SCREEN_WIDTH, 250))
			game_over_txt = font2.render("Game Over, Score : "+str(score), True, BLACK)
			screen.blit(game_over_txt,(100,225))
			replay_txt = font2.render("Press Space to replay", True, BLACK)
			screen.blit(replay_txt,(100,325))



	if tube1_x==-TUBE_WIDTH : tube1_x = 2*TUBE_WIDTH + 3*TUBEx_SPACE; tube1_height = randint(150,225)
	if tube2_x==-TUBE_WIDTH : tube2_x = 2*TUBE_WIDTH + 3*TUBEx_SPACE; tube2_height = randint(150,225)
	if tube3_x==-TUBE_WIDTH : tube3_x = 2*TUBE_WIDTH + 3*TUBEx_SPACE; tube3_height = randint(150,225)

	if start==False :
		BIRD_X = 100
		bird_y = 250
		gravity = 0
		tick = 0
		screen.blit(message, (100,0))

	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
		if event.type == pygame.KEYDOWN:
			if event.key == pygame.K_SPACE:
				if pausing:
					BIRD_X = 100
					bird_y = 250
					tube1_x = SCREEN_WIDTH
					tube2_x = SCREEN_WIDTH + TUBEx_SPACE + TUBE_WIDTH
					tube3_x = SCREEN_WIDTH + 2*TUBEx_SPACE + 2*TUBE_WIDTH
					score = 0
					tick = TICK
					pausing = False
					start = False
					hitable = True
		if event.type == pygame.MOUSEBUTTONDOWN:
			if start :
				if pausing : velocity = 0
				else :
					velocity = -3
					fly.play()
			else :
				tick = 1
				gravity = GRAVITY
				start = True


	pygame.display.flip()

pygame.quit()
