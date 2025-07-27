import snake_classes as sc

# game setup
scale = 30
nx, ny = 17, 15

# pygame setup
sc.pygame.init()
screen = sc.pygame.display.set_mode((scale*(nx+2), scale*(ny+2)))
clock = sc.pygame.time.Clock()
running = True

snake = sc.Snake(scale*((nx+2)//2)+scale/2, scale*((ny+2)//2)+scale/2, scale/2, 0xACF218)

# game loop
_event = None
bPresed = False
while running:
    for event in sc.pygame.event.get():
        if event.type == sc.pygame.QUIT:
            running = False
        if event.type == sc.pygame.KEYDOWN:
            _event = event
            bPresed = True
    
    if bPresed:
        if (snake.head.x-scale/2)%scale==0 and (snake.head.y-scale/2)%scale==0:
            snake.change_direction(_event)
            _event = None
            bPresed = False

    sc.draw_background(screen, scale, nx, ny)
    snake.draw(screen)
    snake.move(1)
    
    sc.pygame.display.flip()
    clock.tick(60)

sc.pygame.quit()

