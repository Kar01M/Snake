import pygame

class Circle:
    def __init__(self, x, y, radius, color):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)
        
class Snake:
    def __init__(self, x, y, radius, color):
        self.head = Circle(x, y, radius, color)
        self.body = []
        self.direction = {'x':0,'y':-1}
    def draw(self, screen):
        self.head.draw(screen)
        for i in self.body:
            i.draw(screen)
    def move(self, speed, scale, nx, ny):
        self.head.x += speed*self.direction['x']
        self.head.y += speed*self.direction['y']
        # stop snake from going out of the borrders
        if self.head.x - scale/2 >= scale and self.head.x + scale/2 <= scale*(nx+1) and self.head.y - scale/2 >= scale and self.head.y + scale/2 <= scale*(ny+1):
            return True
        else: return False
    def change_direction(self, event):
        if event == None: return
        if event.key == pygame.K_w:
            if self.direction['x'] != 0 and self.direction['y'] != 1:
                self.direction['x'] = 0
                self.direction['y'] = -1
        if event.key == pygame.K_a:
            if self.direction['x'] != 1 and self.direction['y'] != 0:
                self.direction['x'] = -1
                self.direction['y'] = 0
        if event.key == pygame.K_s:
            if self.direction['x'] != 0 and self.direction['y'] != -1:
                self.direction['x'] = 0
                self.direction['y'] = 1
        if event.key == pygame.K_d:
            if self.direction['x'] != -1 and self.direction['y'] != 0:
                self.direction['x'] = 1
                self.direction['y'] = 0
    def grow():
        #self.body.append(Circle())
        press

def draw_background(screen, scale, nx, ny):
    screen.fill((0x8F, 0xD1, 0x4F))
    pygame.draw.rect(screen, 0x4C8A00, pygame.Rect(0, 0, (nx+2)*scale, scale)) #góra
    pygame.draw.rect(screen, 0x4C8A00, pygame.Rect(0, (ny+1)*scale, (nx+2)*scale, scale)) #dół
    pygame.draw.rect(screen, 0x4C8A00, pygame.Rect(0, scale, scale, nx*scale)) #prawo
    pygame.draw.rect(screen, 0x4C8A00, pygame.Rect((nx+1)*scale, scale, scale, nx*scale)) #lewo
    #80C22D i A2DE50
    color = 0xA2DE50
    posx, posy = scale, scale
    for i in range(ny):
        for j in range(nx):
            pygame.draw.rect(screen, color, pygame.Rect(posx, posy, scale, scale))
            color = 0x80C22D if color==0xA2DE50 else 0xA2DE50
            posx += scale
        posx = scale
        posy += scale

def is_apple_on_snake(snake, apple_pos):
    if apple_pos==None: return True
    elif snake.head.x == apple_pos['x'] and snake.head.y == apple_pos['y']:
        return True
    else:
        for i in snake.body:
            if i.x == apple_pos['x'] and i.y == apple_pos['y']:
                return True
        return False
            

if __name__ == '__main__':
    print('Hej')
