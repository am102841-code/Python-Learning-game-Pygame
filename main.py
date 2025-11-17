import pygame
import sys
from pygame.locals import *

pygame.init()

WINDOW_WIDTH = 400
WINDOW_HEIGHT = 300
WINDOW = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('My Button!')

BACKGROUND = (255, 255, 255)
BLACK = (0, 0, 0)
BUTTON_COLOR = (200, 100, 255)
BUTTON_CLICK_COLOR = (255, 0, 0)

FONT = pygame.font.Font(None, 24)

class Button():
    def __init__(self, x, y, width, height, color, text, text_color, font_size):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.text = text
        self.text_color = text_color
        self.font_size = font_size
        self.current_color = self.color

    def draw(self, surface):
        rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(surface, self.current_color, rect, border_radius = 10)
        font_obj = pygame.font.Font(None, self.font_size)
        text_surface = font_obj.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=rect.center)
        surface.blit(text_surface, text_rect)

    def is_clicked(self, event):
        if event.type == MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            rect = pygame.Rect(self.x, self.y, self.width, self.height)
            if rect.collidepoint(mouse_pos):
                self.current_color = BUTTON_CLICK_COLOR
                return True
        return False

class ThemeManager(): 
  def __init__(self, background_color, ): 
    self.background_color = background_color 
    self.button_color = button_color 
    self.text_color = text_color 
    self.input_box_color = input_box_color 

light_theme = ThemeManager((0, 0, 0), (100, 100, 150), (0, 0, 0), (200, 200, 200))

class InputBox(): 
    def __init__(self, x, y , width, height, text=""): 
        self.rect = pygame.Rect(x, y, width, height) 
        self.color_inactive = (200, 200, 200)
        self.color_active = (150, 150, 150)
        self.color = self.color_inactive
        self.text = text
        self.font = pygame.font.Font(None, 48)
        self.txt_surface = self.font.render(self.text, True, BLACK)
        self.active = False 
        self.cursor_visible = True 
        self.cursor_counter = 0 # frame counter 

    def update_text(self):
        self.txt_surface = self.font.render(self.text, True, BLACK) 

    def handle_event(self, event): 
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.active = True  
            else: 
                self.active = False 
            self.color = self.color_active if self.active else self.color_inactive 

        if event.type == pygame.KEYDOWN and self.active: 
            if event.key == pygame.K_RETURN: 
                pass
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else: 
                self.text += event.unicode
            self.update_text()
        
    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect, border_radius=10)  # draw rectangle first
        surface.blit(self.txt_surface, (self.rect.x + 5, self.rect.y + 5))   # draw text on top

        if self.active and self.cursor_visible:
            cursor_x = self.rect.x + 5 + self.txt_surface.get_width() + 2
            pygame.draw.line(surface, (0,0,0), 
                             (cursor_x, self.rect.y + 5), 
                             (cursor_x, self.rect.y + self.rect.height - 5), 2)

        self.cursor_counter += 1
        if self.cursor_counter % 30 == 0:
            self.cursor_visible = not self.cursor_visible


def run_code(user_input):
    try: 
        result = eval(user_input)
    except: 
        result = "Error"
    return result 




button = Button(WINDOW_WIDTH//2 - 50 + 75.67, WINDOW_HEIGHT//2 - 25, 100, 50, BUTTON_COLOR, 'Run', BLACK, 24)
clearButton = Button(WINDOW_WIDTH/2 - 125, WINDOW_HEIGHT//2 - 25, 100, 50, (255, 0, 0), 'Clear', BLACK, 24)
input_box = InputBox(50, 50, 300, 40, "")
result_text = ""




def main():
    global result_text
    clock = pygame.time.Clock()
    
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

            input_box.handle_event(event)  # always handle event first

            if event.type == MOUSEBUTTONUP:
                button.current_color = button.color

            if event.type == MOUSEBUTTONDOWN:
                if button.is_clicked(event):
                    result_text = run_code(input_box.text)
                    
                if clearButton.is_clicked(event): 
                  input_box.text = ''
                  input_box.update_text()

        WINDOW.fill(BACKGROUND)
        input_box.draw(WINDOW)
        button.draw(WINDOW)
        clearButton.draw(WINDOW)
        result_surface = FONT.render(str(result_text), True, BLACK)
        WINDOW.blit(result_surface, (50, 120))
        pygame.display.update()
        clock.tick(60)


if __name__ == "__main__":
    main()
