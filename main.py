import pygame
import random

# constants for the screen dimensions
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 720

# colors used in the game
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)

def main(): 
  # GAME SETUP
  
  # intialize pygame
  pygame.init()

  # creating the game window
  screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
  
  # title of the window
  pygame.display.set_caption('Pong')

  # clock to control time
  clock = pygame.time.Clock()
  
    # variable to track if the game has started
  started = False
  
  
  # game paddles
  
  
  paddle_1_rect = pygame.Rect(30, 0, 7, 100)
  paddle_2_rect = pygame.Rect(SCREEN_WIDTH - 50, 0, 7, 100)

  # variables to track the movement of the paddles
  paddle_1_move = 0
  paddle_2_move = 0

  # ball setup  
  ball_rect = pygame.Rect(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 25, 25)

  # randomize the speed of the ball 
  ball_accel_x = random.randint(2, 4) * 0.1
  ball_accel_y = random.randint(2, 4) * 0.1

  # randomize the direction of the ball
  if random.randint(1, 2) == 1:
    ball_accel_x *= -1
  if random.randint(1, 2) == 1:
    ball_accel_y *= -1

  # GAME LOOP
  while True:
    
    
    # fill the screen with black color
    screen.fill(COLOR_BLACK)
    
    # make the ball move after 3 seconds
    if not started:
      # load the Consolas font
      font = pygame.font.SysFont('Consolas', 30)
      
      # draw some text to the center of the screen
      text = font.render('Press Space to Start', True, COLOR_WHITE)
      text_rect = text.get_rect()
      text_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
      screen.blit(text, text_rect)
      
      # update the display
      pygame.display.flip()
      clock.tick(60)

      for event in pygame.event.get():
        if event.type == pygame.QUIT:
          pygame.quit()
          return
        if event.type == pygame.KEYDOWN:
          if event.key == pygame.K_SPACE:
            started = True


    # getting the time passed since the last frame
    delta_time = clock.tick(60)

    # checking for events
    for event in pygame.event.get():

      # if the user exits the window
      if event.type == pygame.QUIT:

        # exit the function, to finish the game
        return

      # if the user is pressing a key
      if event.type == pygame.KEYDOWN:

        # PLAYER 1
        # if the key is W, set the movement of paddle_1 to go up
        if event.key == pygame.K_w:
          paddle_1_move = -0.5

        # if the key is S, set the movement of paddle_1 to go down
        if event.key == pygame.K_s:
          paddle_1_move = 0.5

        # PLAYER 2
        # if the key is the up arrow, set the movement of paddle_2 to go up
        if event.key == pygame.K_UP:
          paddle_2_move = -0.5
        # if the key is the down arrow, set the movement of paddle_2 to go down
        if event.key == pygame.K_DOWN:
          paddle_2_move = 0.5

      # if the player released a key
      if event.type == pygame.KEYUP:
        # if the key released is w or s, stop the movement of paddle_1
        if event.key == pygame.K_w or event.key == pygame.K_s: 
          paddle_1_move = 0.0

        # if the key released is the up or down arrow, stop the movement of paddle_2
        if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
          paddle_2_move = 0.0

    # move the paddles according to their movement variables and the time passed since the last frame
    paddle_1_rect.top += paddle_1_move * delta_time
    paddle_2_rect.top += paddle_2_move * delta_time

    # if paddle_1 is going out of the screen by the top, set it to the maximum to limit its movement
    if paddle_1_rect.top < 0:
      paddle_1_rect.top = 0
    
    # paddle_2 is going out of the screen by the bottom, do the same thing   
    if paddle_1_rect.bottom > SCREEN_HEIGHT:
      paddle_1_rect.bottom = SCREEN_HEIGHT

    # do the same thing with paddle_2
    if paddle_2_rect.top < 0:
      paddle_2_rect.top = 0
    if paddle_2_rect.bottom > SCREEN_HEIGHT:
      paddle_2_rect.bottom = SCREEN_HEIGHT      

    # if the ball goes out of bounds by the top
    if ball_rect.top < 0:
      # invert its vertical velocity 
      ball_accel_y *= -1
      # add a bit of y to it to not trigger the above code again
      ball_rect.top = 0
    # do the same thing with the bottom
    if ball_rect.bottom > SCREEN_HEIGHT - ball_rect.height:
      ball_accel_y *= -1
      ball_rect.top = SCREEN_HEIGHT - ball_rect.height

    # if the ball goes out of bounds, end the game 
    if ball_rect.left <= 0 or ball_rect.left >= SCREEN_WIDTH:
      return

    # if the ball collides with paddle_1
    if paddle_1_rect.colliderect(ball_rect) and paddle_1_rect.left < ball_rect.left:
      ball_accel_x *= -1
      ball_rect.left += 5
    # do the same with paddle_2_rect
    if paddle_2_rect.colliderect(ball_rect) and paddle_2_rect.left > ball_rect.left:
      ball_accel_x *= -1
      ball_rect.left -= 5

    # move the ball only if the game has started
    if started:
      # move the ball
      ball_rect.left += ball_accel_x * delta_time 
      ball_rect.top += ball_accel_y * delta_time

    # draw the paddles with the white color
    pygame.draw.rect(screen, COLOR_WHITE, paddle_1_rect)
    pygame.draw.rect(screen, COLOR_WHITE, paddle_2_rect)

    # draw the ball with the white color
    pygame.draw.rect(screen, COLOR_WHITE, ball_rect)

    # update the display
    pygame.display.update()

# run the game
if __name__ == '__main__':
  main()