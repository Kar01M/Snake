import snake_classes as sc
import random

# game setup
scale = 30 #!!! musi być wielokrotnością 2
nx, ny = 17, 15
speed = 1
wynik = 0

# pygame setup
sc.pygame.init()
screen = sc.pygame.display.set_mode((scale*(nx+2), scale*(ny+2)))
clock = sc.pygame.time.Clock()
running = True

snake = sc.Snake(scale*((nx+2)//2)+scale/2, scale*((ny+2)//2)+scale/2, scale/2, 0xACF218)
endgame_text = sc.pygame.font.SysFont(None, 80).render('Koniec gry', True, 0x000000)
endgame_text_rect = endgame_text.get_rect(center=(scale*(nx+2) // 2, scale*(ny+2) // 2))
apple_pos = None

# game loop
exec_event = None
bPresed_tomove = False
bEnd_game = False
bGenerated_apple = False
while running and not bEnd_game:
    for event in sc.pygame.event.get():
        if event.type == sc.pygame.QUIT:
            running = False
        if event.type == sc.pygame.KEYDOWN:
            exec_event = event
            bPresed_tomove = True

    # generating apples
    if not bGenerated_apple:
        while sc.is_apple_on_snake(snake, apple_pos):
            apple_pos = {'x' : random.randint(1, nx)*scale+scale/2,
                         'y' : random.randint(1, ny)*scale+scale/2}
        bGenerated_apple = True
    
    # changing movement diraction handler
    if bPresed_tomove:
        if (snake.head.x-scale/2)%scale==0 and (snake.head.y-scale/2)%scale==0:
            snake.change_direction(exec_event)
            exec_event = None
            bPresed_tomove = False
    
    sc.draw_background(screen, scale, nx, ny)
    snake.draw(screen)
    if bGenerated_apple:
        sc.pygame.draw.circle(screen, 'red', (apple_pos['x'], apple_pos['y']), scale/2)
    bEnd_game = not snake.move(speed, scale, nx, ny)

    # grow snake
    if bGenerated_apple and sc.is_apple_on_snake(snake, apple_pos):
        print('Grow!!!')
        speed += 1
        bGenerated_apple = False

    sc.pygame.display.flip()
    clock.tick(60)
    
# end game loop
if running:
    sc.draw_background(screen, scale, nx, ny)
    snake.draw(screen)
    screen.blit(endgame_text, endgame_text_rect)
    sc.pygame.display.flip()
    sc.pygame.display.flip()
    while bEnd_game:
        for event in sc.pygame.event.get():
            if event.type == sc.pygame.QUIT:
                bEnd_game = False
        
sc.pygame.quit()

