
import pytest
import pygame
import os
from unittest.mock import MagicMock, patch

# Mocking pygame before it's imported by the game file
import sys
sys.modules['pygame'] = MagicMock()

from game_final import Snake, Food, Obstacle, get_high_score, save_high_score, SCREEN_WIDTH, SCREEN_HEIGHT, SNAKE_BLOCK_SIZE

@pytest.fixture
def snake():
    """Provides a default Snake instance for testing."""
    return Snake()

@pytest.fixture
def food():
    """Provides a default Food instance for testing."""
    return Food()

@pytest.fixture
def obstacles(snake):
    """Provides a default Obstacle instance for testing."""
    return Obstacle(1, snake)

class TestSnake:
    def test_initialization(self, snake):
        assert snake.length == 1
        assert snake.positions == [[SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2]]
        assert snake.direction == "RIGHT"
        assert snake.speed == 12

    def test_get_head_position(self, snake):
        assert snake.get_head_position() == [SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2]

    def test_turn(self, snake):
        snake.turn((-1, 0)) # Turn left
        assert snake.direction == "LEFT"
        snake.turn((0, 1)) # Turn down
        assert snake.direction == "DOWN"

    def test_turn_reversal_prevention(self, snake):
        snake.length = 2
        snake.direction = "RIGHT"
        snake.turn((-1, 0)) # Attempt to turn left (reverse)
        assert snake.direction == "RIGHT"

    def test_move(self, snake):
        initial_pos = snake.get_head_position().copy()
        snake.move()
        expected_pos = [initial_pos[0] + SNAKE_BLOCK_SIZE, initial_pos[1]]
        assert snake.get_head_position() == expected_pos

    def test_screen_wrapping(self, snake):
        snake.positions = [[SCREEN_WIDTH - SNAKE_BLOCK_SIZE, SCREEN_HEIGHT // 2]]
        snake.direction = "RIGHT"
        snake.move()
        assert snake.get_head_position()[0] == 0

    def test_reset(self, snake):
        snake.length = 5
        snake.speed = 20
        snake.reset()
        assert snake.length == 1
        assert snake.speed == 12

    def test_collision_with_self(self, snake):
        snake.positions = [[100, 50], [110, 50], [100, 50]]
        assert snake.check_collision_with_self() is True

class TestFood:
    def test_randomize_position(self, food, snake, obstacles):
        food.randomize_position(snake, obstacles)
        assert list(food.position) not in snake.positions
        food_rect = pygame.Rect(food.position[0], food.position[1], SNAKE_BLOCK_SIZE, SNAKE_BLOCK_SIZE)
        for obstacle in obstacles.obstacles:
            assert not food_rect.colliderect(obstacle)

class TestObstacle:
    def test_generate_obstacles(self, snake):
        obstacles = Obstacle(2, snake)
        assert len(obstacles.obstacles) == 8 # level * 4
        for obstacle in obstacles.obstacles:
            for segment in snake.positions:
                segment_rect = pygame.Rect(segment[0], segment[1], SNAKE_BLOCK_SIZE, SNAKE_BLOCK_SIZE)
                assert not obstacle.colliderect(segment_rect)

    def test_check_collision(self, obstacles):
        snake_head = obstacles.obstacles[0].topleft
        assert obstacles.check_collision(snake_head) is True

def test_high_score_functions():
    """Tests reading and writing the high score."""
    test_file = "test_high_score.txt"
    if os.path.exists(test_file):
        os.remove(test_file)

    with patch('game_final.HIGH_SCORE_FILE', test_file):
        assert get_high_score() == 0
        save_high_score(100)
        assert get_high_score() == 100

    if os.path.exists(test_file):
        os.remove(test_file)

