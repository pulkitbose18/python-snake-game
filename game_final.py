import pygame
import random
import sys
import logging
import os

# ==============================================================================
# Logging Setup
# ==============================================================================

def setup_logging():
    """Sets up the logging for the game."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler("snake_game.log"),
            logging.StreamHandler()  # This will also print logs to the console
        ]
    )

# ==============================================================================
# Initialization
# ==============================================================================

# Initialize Pygame and its mixer module
pygame.init()
pygame.mixer.init()

# ==============================================================================
# Sound Effects
# ==============================================================================

# Load sound effects. If files are not found, set them to None.
try:
    script_dir = os.path.dirname(__file__)
    eat_sound = pygame.mixer.Sound(os.path.join(script_dir, "eat.wav"))
    game_over_sound = pygame.mixer.Sound(os.path.join(script_dir, "game_over.mp3")) # Changed from .wav to .mp3
except pygame.error:
    logging.warning("Sound files not found. Game will run without sound.")
    eat_sound = None
    game_over_sound = None

# ==============================================================================
# Game Constants
# ==============================================================================

# Screen dimensions
SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 720

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Level colors
LEVEL_COLORS = [
    ((144, 238, 144), (255, 0, 0), (255, 255, 255), BLACK),  # Level 1: Light green bg, red snake, white obstacles, black UI
    ((173, 216, 230), (255, 165, 0), (0, 0, 0), BLACK),      # Level 2: Light blue bg, orange snake, black obstacles, black UI
    ((255, 182, 193), (0, 128, 0), (255, 255, 0), BLACK),      # Level 3: Light pink bg, green snake, yellow obstacles, black UI
    ((240, 230, 140), (75, 0, 130), (255, 20, 147), BLACK),    # Level 4: Khaki bg, indigo snake, deep pink obstacles, black UI
    ((255, 250, 205), (0, 0, 128), (139, 0, 0), BLACK)       # Level 5: Lemon chiffon bg, navy snake, dark red obstacles, black UI
]

# Snake properties
SNAKE_BLOCK_SIZE = 10
INITIAL_SNAKE_SPEED = 12

# Obstacle dimensions
OBSTACLE_WIDTH_BLOCKS = 6
OBSTACLE_HEIGHT_BLOCKS = 3

# Obstacle dimensions
OBSTACLE_WIDTH_BLOCKS = 6
OBSTACLE_HEIGHT_BLOCKS = 3

# Font
FONT = pygame.font.SysFont(None, 35)

# High score file
HIGH_SCORE_FILE = "high_score.txt"

# ==============================================================================
# Display Setup
# ==============================================================================

# Set up the display surface
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game")

# ==============================================================================
# High Score Functions
# ==============================================================================

def get_high_score():
    """Reads the high score from the high score file."""
    try:
        with open(HIGH_SCORE_FILE, "r") as file:
            return int(file.read())
    except FileNotFoundError:
        return 0

def save_high_score(score):
    """Saves the high score to the high score file."""
    with open(HIGH_SCORE_FILE, "w") as file:
        file.write(str(score))

# ==============================================================================
# Game Object Classes
# ==============================================================================

class Snake:
    """Represents the snake in the game."""
    def __init__(self):
        """Initializes the snake."""
        self.length = 1
        self.positions = [[SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2]]
        self.direction = "RIGHT"
        self.speed = INITIAL_SNAKE_SPEED

    def get_head_position(self):
        """Returns the position of the snake's head."""
        return self.positions[0]

    def turn(self, new_direction_vector):
        """Changes the direction of the snake."""
        # Prevent the snake from reversing
        if self.length > 1:
            current_direction_vector = self.get_direction_vector()
            if new_direction_vector[0] == -current_direction_vector[0] and new_direction_vector[1] == -current_direction_vector[1]:
                return

        if new_direction_vector == (-1, 0):
            self.direction = "LEFT"
        elif new_direction_vector == (1, 0):
            self.direction = "RIGHT"
        elif new_direction_vector == (0, -1):
            self.direction = "UP"
        elif new_direction_vector == (0, 1):
            self.direction = "DOWN"

    def move(self):
        """Moves the snake one step in its current direction."""
        current_head_position = self.get_head_position()
        direction_x, direction_y = self.get_direction_vector()
        new_head_position = [current_head_position[0] + (direction_x * SNAKE_BLOCK_SIZE),
                             current_head_position[1] + (direction_y * SNAKE_BLOCK_SIZE)]

        # Wrap around the screen
        if new_head_position[0] >= SCREEN_WIDTH:
            new_head_position[0] = 0
        elif new_head_position[0] < 0:
            new_head_position[0] = SCREEN_WIDTH - SNAKE_BLOCK_SIZE
        if new_head_position[1] >= SCREEN_HEIGHT:
            new_head_position[1] = 0
        elif new_head_position[1] < 0:
            new_head_position[1] = SCREEN_HEIGHT - SNAKE_BLOCK_SIZE

        self.positions.insert(0, new_head_position)
        if len(self.positions) > self.length:
            self.positions.pop()

    def get_direction_vector(self):
        """Returns the direction vector based on the current direction string."""
        if self.direction == "RIGHT":
            return (1, 0)
        elif self.direction == "LEFT":
            return (-1, 0)
        elif self.direction == "UP":
            return (0, -1)
        elif self.direction == "DOWN":
            return (0, 1)

    def reset(self):
        """Resets the snake to its initial state."""
        self.length = 1
        self.positions = [[SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2]]
        self.direction = "RIGHT"
        self.speed = INITIAL_SNAKE_SPEED

    def draw(self, surface, color):
        """Draws the snake on the given surface."""
        for segment in self.positions:
            pygame.draw.rect(surface, color, [segment[0], segment[1], SNAKE_BLOCK_SIZE, SNAKE_BLOCK_SIZE])

    def check_collision_with_self(self):
        """Checks if the snake has collided with itself."""
        return self.get_head_position() in self.positions[1:]

class Food:
    """Represents the food in the game."""
    def __init__(self):
        """Initializes the food."""
        self.position = (0, 0)

    def randomize_position(self, snake, obstacles):
        """Sets the food to a new random position that is not on the snake or obstacles."""
        while True:
            self.position = (random.randrange(0, SCREEN_WIDTH // SNAKE_BLOCK_SIZE) * SNAKE_BLOCK_SIZE,
                             random.randrange(0, SCREEN_HEIGHT // SNAKE_BLOCK_SIZE) * SNAKE_BLOCK_SIZE)
            
            if list(self.position) in snake.positions:
                continue

            food_rect = pygame.Rect(self.position[0], self.position[1], SNAKE_BLOCK_SIZE, SNAKE_BLOCK_SIZE)
            obstacle_collision = False
            for obstacle in obstacles.obstacles:
                # Inflate the obstacle rect to ensure a reasonable distance from food
                inflated_obstacle = obstacle.inflate(2 * SNAKE_BLOCK_SIZE, 2 * SNAKE_BLOCK_SIZE)
                if food_rect.colliderect(inflated_obstacle):
                    obstacle_collision = True
                    break
            if obstacle_collision:
                continue
            
            break

    def draw(self, surface):
        """Draws the food on the given surface."""
        pygame.draw.rect(surface, BLACK, [self.position[0], self.position[1], SNAKE_BLOCK_SIZE, SNAKE_BLOCK_SIZE])

class Obstacle:
    """Represents the obstacles in the game."""
    def __init__(self, level, snake):
        """Initializes the obstacles for a given level."""
        self.level = level
        self.obstacles = []
        self.generate_obstacles(snake)

    def generate_obstacles(self, snake):
        """Generates a new set of obstacles that do not collide with the snake or each other."""
        self.obstacles.clear()
        snake_head_rect = pygame.Rect(snake.get_head_position()[0], snake.get_head_position()[1], SNAKE_BLOCK_SIZE, SNAKE_BLOCK_SIZE)
        
        for _ in range(self.level * 4):
            while True:
                obstacle_x = random.randrange(0, SCREEN_WIDTH // SNAKE_BLOCK_SIZE) * SNAKE_BLOCK_SIZE
                obstacle_y = random.randrange(0, SCREEN_HEIGHT // SNAKE_BLOCK_SIZE) * SNAKE_BLOCK_SIZE
                new_obstacle = pygame.Rect(obstacle_x, obstacle_y, OBSTACLE_WIDTH_BLOCKS * SNAKE_BLOCK_SIZE, OBSTACLE_HEIGHT_BLOCKS * SNAKE_BLOCK_SIZE)
                
                # Check for collision with snake's body
                snake_body_collision = False
                for segment_pos in snake.positions:
                    segment_rect = pygame.Rect(segment_pos[0], segment_pos[1], SNAKE_BLOCK_SIZE, SNAKE_BLOCK_SIZE)
                    if new_obstacle.colliderect(segment_rect):
                        snake_body_collision = True
                        break
                if snake_body_collision:
                    continue

                obstacle_collision = False
                for obstacle in self.obstacles:
                    if new_obstacle.colliderect(obstacle):
                        obstacle_collision = True
                        break
                if obstacle_collision:
                    continue

                self.obstacles.append(new_obstacle)
                break

    def draw(self, surface, color):
        """Draws the obstacles on the given surface."""
        for obstacle in self.obstacles:
            pygame.draw.rect(surface, color, obstacle)

    def check_collision(self, snake_head):
        """Checks if the snake has collided with any obstacle."""
        head_rect = pygame.Rect(snake_head[0], snake_head[1], SNAKE_BLOCK_SIZE, SNAKE_BLOCK_SIZE)
        for obstacle in self.obstacles:
            if head_rect.colliderect(obstacle):
                return True
        return False

# ==============================================================================
# Drawing Functions
# ==============================================================================

def draw_grid(surface, ui_color):
    """Draws the grid on the screen."""
    for x in range(0, SCREEN_WIDTH, SNAKE_BLOCK_SIZE):
        pygame.draw.line(surface, ui_color, (x, 0), (x, SCREEN_HEIGHT))
    for y in range(0, SCREEN_HEIGHT, SNAKE_BLOCK_SIZE):
        pygame.draw.line(surface, ui_color, (0, y), (SCREEN_WIDTH, y))

def display_score(surface, score, high_score, ui_color):
    """Displays the current score and high score."""
    score_text = FONT.render(f"Score: {score}  High Score: {high_score}", True, ui_color)
    surface.blit(score_text, [10, 10])

def display_speed(surface, speed, level, ui_color):
    """Displays the current speed and level."""
    speed_text = FONT.render(f"Speed: {speed} (Level {level})", True, ui_color)
    surface.blit(speed_text, [SCREEN_WIDTH - 250, 10])

# ==============================================================================
# Game Screens
# ==============================================================================

def game_over_screen(surface, score, high_score):
    """Displays the game over screen."""
    surface.fill(BLACK)
    game_over_text = FONT.render(f"Game Over! Your Score: {score}  High Score: {high_score}", True, WHITE)
    surface.blit(game_over_text, [SCREEN_WIDTH / 2 - 200, SCREEN_HEIGHT / 2 - 50])
    pygame.display.update()
    pygame.time.delay(2000)

def start_menu():
    """Displays the start menu."""
    menu = True
    while menu:
        screen.fill(BLACK)
        title_font = pygame.font.SysFont(None, 100)
        title_text = title_font.render("Snake Game", True, WHITE)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 200))
        screen.blit(title_text, title_rect)

        start_font = pygame.font.SysFont(None, 50)
        start_text = start_font.render("Press S to Start or Q to Quit", True, WHITE)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(start_text, start_rect)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s:
                    menu = False
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

# ==============================================================================
# Main Game Loop
# ==============================================================================

def game_loop():
    """The main loop of the game."""
    while True:
        snake = Snake()
        food = Food()
        level = 1
        obstacles = Obstacle(level, snake)
        food.randomize_position(snake, obstacles)
        high_score = get_high_score()
        paused = False
        game_over = False
        clock = pygame.time.Clock() # Create clock once

        while not game_over:
            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p:
                        paused = not paused
                    elif not paused:
                        if event.key == pygame.K_UP or event.key == pygame.K_w:
                            snake.turn((0, -1))
                        elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                            snake.turn((0, 1))
                        elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                            snake.turn((-1, 0))
                        elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                            snake.turn((1, 0))

            # Pause logic
            if paused:
                pause_font = pygame.font.SysFont(None, 50)
                pause_text = pause_font.render("Paused - Press P to Resume", True, WHITE)
                screen.blit(pause_text, [SCREEN_WIDTH / 2 - 250, SCREEN_HEIGHT / 2])
                pygame.display.update()
                continue

            # Game logic
            snake.move()

            # Food collision
            if tuple(snake.get_head_position()) == food.position:
                if eat_sound:
                    eat_sound.play()
                snake.length += 1
                food.randomize_position(snake, obstacles)
                if (snake.length - 1) % 5 == 0 and snake.length > 1:
                    level += 1
                    snake.speed += 2
                    obstacles = Obstacle(level, snake)

            # Game over conditions
            if snake.check_collision_with_self() or obstacles.check_collision(snake.get_head_position()):
                if game_over_sound:
                    game_over_sound.play()
                if snake.length - 1 > high_score:
                    save_high_score(snake.length - 1)
                    high_score = snake.length - 1
                game_over = True

            # Drawing everything
            background_color, snake_color, obstacle_color, ui_color = LEVEL_COLORS[(level - 1) % len(LEVEL_COLORS)]
            screen.fill(background_color)
            draw_grid(screen, ui_color)
            snake.draw(screen, snake_color)
            food.draw(screen)
            obstacles.draw(screen, obstacle_color)
            display_score(screen, snake.length - 1, high_score, ui_color)
            display_speed(screen, snake.speed, level, ui_color)
            pygame.display.update()

            # Control the frame rate
            clock.tick(snake.speed)

        # After game over
        game_over_screen(screen, snake.length - 1, get_high_score())
        start_menu()

# ==============================================================================
# Entry Point
# ==============================================================================

if __name__ == '__main__':
    setup_logging()
    try:
        start_menu()
        pygame.time.delay(100) # Add a small delay to prevent input bleed-through
        game_loop()
    except Exception as e:
        logging.exception("An unexpected error occurred", exc_info=True)
        pygame.quit()
        sys.exit()