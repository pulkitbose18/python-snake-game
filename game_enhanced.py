#!/usr/bin/env python3
"""
Enhanced Snake Game with Advanced Architecture

A modern implementation of the classic Snake game featuring:
- State management system
- Configuration management
- Resource management
- Event system
- Performance optimizations
- Enhanced error handling
"""

import pygame
import random
import sys
import logging
import os
import json
import traceback
from enum import Enum
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
from abc import ABC, abstractmethod

# ==============================================================================
# Enhanced Logging Setup
# ==============================================================================

def setup_logging(log_file: str = "snake_game.log", level: int = logging.INFO) -> None:
    """Enhanced logging setup with better formatting and error handling."""
    try:
        logging.basicConfig(
            level=level,
            format="%(asctime)s [%(levelname)8s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        logging.info("Logging system initialized successfully")
    except Exception as e:
        print(f"Failed to initialize logging: {e}")
        # Fallback to basic logging
        logging.basicConfig(level=logging.ERROR)

# ==============================================================================
# Game States
# ==============================================================================

class GameState(Enum):
    """Enumeration of possible game states."""
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"
    SETTINGS = "settings"
    QUIT = "quit"

# ==============================================================================
# Configuration Management
# ==============================================================================

class ConfigManager:
    """Manages game configuration from JSON files."""
    
    def __init__(self, config_file: str = "config.json"):
        self.config_file = config_file
        self.config = {}
        self.logger = logging.getLogger(__name__)
        self.load_config()
    
    def load_config(self) -> None:
        """Load configuration from JSON file."""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r') as f:
                    self.config = json.load(f)
                self.logger.info(f"Configuration loaded from {self.config_file}")
            else:
                self.logger.warning(f"Config file {self.config_file} not found, using defaults")
                self._create_default_config()
        except Exception as e:
            self.logger.error(f"Failed to load config: {e}")
            self._create_default_config()
    
    def _create_default_config(self) -> None:
        """Create default configuration."""
        self.config = {
            "display": {"screen_width": 1280, "screen_height": 720, "fps_cap": 60},
            "gameplay": {"initial_snake_speed": 12, "snake_block_size": 10},
            "audio": {"enabled": True, "volume": 0.7}
        }
    
    def get(self, path: str, default=None) -> Any:
        """Get configuration value using dot notation."""
        keys = path.split('.')
        value = self.config
        try:
            for key in keys:
                value = value[key]
            return value
        except (KeyError, TypeError):
            self.logger.warning(f"Config key '{path}' not found, using default: {default}")
            return default
    
    def set(self, path: str, value: Any) -> None:
        """Set configuration value using dot notation."""
        keys = path.split('.')
        config = self.config
        for key in keys[:-1]:
            config = config.setdefault(key, {})
        config[keys[-1]] = value
    
    def save_config(self) -> None:
        """Save current configuration to file."""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
            self.logger.info("Configuration saved successfully")
        except Exception as e:
            self.logger.error(f"Failed to save config: {e}")

# ==============================================================================
# Settings Management
# ==============================================================================

class SettingsManager:
    """Manages user settings and preferences."""
    
    def __init__(self, settings_file: str = "user_settings.json"):
        self.settings_file = settings_file
        self.settings = {}
        self.logger = logging.getLogger(__name__)
        self.load_settings()
    
    def load_settings(self) -> None:
        """Load user settings from file."""
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r') as f:
                    self.settings = json.load(f)
                self.logger.info("User settings loaded successfully")
            else:
                self.settings = self._get_default_settings()
                self.save_settings()
        except Exception as e:
            self.logger.error(f"Failed to load settings: {e}")
            self.settings = self._get_default_settings()
    
    def _get_default_settings(self) -> Dict[str, Any]:
        """Get default user settings."""
        return {
            "audio_enabled": True,
            "volume": 0.7,
            "show_grid": True,
            "show_fps": False,
            "controls": {
                "up": ["K_UP", "K_w"],
                "down": ["K_DOWN", "K_s"],
                "left": ["K_LEFT", "K_a"],
                "right": ["K_RIGHT", "K_d"],
                "pause": ["K_p"],
                "quit": ["K_q"]
            }
        }
    
    def get(self, key: str, default=None) -> Any:
        """Get setting value."""
        return self.settings.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """Set setting value."""
        self.settings[key] = value
        self.save_settings()
    
    def save_settings(self) -> None:
        """Save settings to file."""
        try:
            with open(self.settings_file, 'w') as f:
                json.dump(self.settings, f, indent=2)
            self.logger.info("Settings saved successfully")
        except Exception as e:
            self.logger.error(f"Failed to save settings: {e}")

# ==============================================================================
# Resource Management
# ==============================================================================

class ResourceManager:
    """Centralized resource loading and management."""
    
    def __init__(self, config: ConfigManager):
        self.config = config
        self.logger = logging.getLogger(__name__)
        self.fonts = {}
        self.sounds = {}
        self.images = {}
        self.load_resources()
    
    def load_resources(self) -> None:
        """Load all game resources."""
        self._load_fonts()
        self._load_sounds()
        self.logger.info("Resources loaded successfully")
    
    def _load_fonts(self) -> None:
        """Load game fonts."""
        try:
            font_size = self.config.get('ui.font_size', 35)
            title_font_size = self.config.get('ui.title_font_size', 100)
            menu_font_size = self.config.get('ui.menu_font_size', 50)
            
            self.fonts['default'] = pygame.font.SysFont(None, font_size)
            self.fonts['title'] = pygame.font.SysFont(None, title_font_size)
            self.fonts['menu'] = pygame.font.SysFont(None, menu_font_size)
            self.logger.info("Fonts loaded successfully")
        except Exception as e:
            self.logger.error(f"Failed to load fonts: {e}")
            # Fallback fonts
            self.fonts['default'] = pygame.font.Font(None, 35)
            self.fonts['title'] = pygame.font.Font(None, 100)
            self.fonts['menu'] = pygame.font.Font(None, 50)
    
    def _load_sounds(self) -> None:
        """Load game sounds."""
        if not self.config.get('audio.enabled', True):
            self.logger.info("Audio disabled, skipping sound loading")
            return
            
        try:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            sound_files = self.config.get('audio.sound_files', {})
            
            for sound_name, filename in sound_files.items():
                sound_path = os.path.join(script_dir, filename)
                if os.path.exists(sound_path):
                    self.sounds[sound_name] = pygame.mixer.Sound(sound_path)
                    volume = self.config.get('audio.volume', 0.7)
                    self.sounds[sound_name].set_volume(volume)
                else:
                    self.logger.warning(f"Sound file not found: {sound_path}")
                    self.sounds[sound_name] = None
            
            self.logger.info("Sounds loaded successfully")
        except Exception as e:
            self.logger.error(f"Failed to load sounds: {e}")
            self.sounds = {}
    
    def get_font(self, name: str) -> pygame.font.Font:
        """Get font by name."""
        return self.fonts.get(name, self.fonts.get('default'))
    
    def get_sound(self, name: str) -> Optional[pygame.mixer.Sound]:
        """Get sound by name."""
        return self.sounds.get(name)
    
    def play_sound(self, name: str) -> None:
        """Play sound by name."""
        sound = self.get_sound(name)
        if sound:
            try:
                sound.play()
            except Exception as e:
                self.logger.error(f"Failed to play sound '{name}': {e}")

# ==============================================================================
# Event System
# ==============================================================================

class EventManager:
    """Decoupled event handling system."""
    
    def __init__(self):
        self.listeners = {}
        self.logger = logging.getLogger(__name__)
    
    def subscribe(self, event_type: str, callback) -> None:
        """Subscribe to an event type."""
        if event_type not in self.listeners:
            self.listeners[event_type] = []
        self.listeners[event_type].append(callback)
    
    def unsubscribe(self, event_type: str, callback) -> None:
        """Unsubscribe from an event type."""
        if event_type in self.listeners:
            try:
                self.listeners[event_type].remove(callback)
            except ValueError:
                pass
    
    def emit(self, event_type: str, data=None) -> None:
        """Emit an event to all subscribers."""
        if event_type in self.listeners:
            for callback in self.listeners[event_type]:
                try:
                    callback(data)
                except Exception as e:
                    self.logger.error(f"Error in event callback for '{event_type}': {e}")

# ==============================================================================
# Game State Management
# ==============================================================================

class GameStateManager:
    """Manages game state transitions and current state."""
    
    def __init__(self, event_manager: EventManager):
        self.current_state = GameState.MENU
        self.previous_state = None
        self.event_manager = event_manager
        self.logger = logging.getLogger(__name__)
    
    def change_state(self, new_state: GameState) -> None:
        """Change to a new game state."""
        if new_state != self.current_state:
            self.previous_state = self.current_state
            self.current_state = new_state
            self.logger.info(f"State changed: {self.previous_state.value} -> {new_state.value}")
            self.event_manager.emit('state_changed', {
                'previous': self.previous_state,
                'current': self.current_state
            })
    
    def get_state(self) -> GameState:
        """Get current game state."""
        return self.current_state
    
    def is_state(self, state: GameState) -> bool:
        """Check if current state matches given state."""
        return self.current_state == state
    
    def can_transition_to(self, target_state: GameState) -> bool:
        """Check if transition to target state is valid."""
        # Define valid state transitions
        valid_transitions = {
            GameState.MENU: [GameState.PLAYING, GameState.SETTINGS, GameState.QUIT],
            GameState.PLAYING: [GameState.PAUSED, GameState.GAME_OVER, GameState.MENU],
            GameState.PAUSED: [GameState.PLAYING, GameState.MENU],
            GameState.GAME_OVER: [GameState.MENU, GameState.PLAYING],
            GameState.SETTINGS: [GameState.MENU],
        }
        
        return target_state in valid_transitions.get(self.current_state, [])

# ==============================================================================
# Enhanced Game Objects
# ==============================================================================

@dataclass
class Position:
    """Represents a 2D position."""
    x: int
    y: int
    
    def __add__(self, other):
        return Position(self.x + other.x, self.y + other.y)
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def to_tuple(self) -> Tuple[int, int]:
        return (self.x, self.y)

class GameObject(ABC):
    """Abstract base class for all game objects."""
    
    def __init__(self, position: Position):
        self.position = position
    
    @abstractmethod
    def update(self, dt: float) -> None:
        """Update the game object."""
        pass
    
    @abstractmethod
    def draw(self, surface: pygame.Surface) -> None:
        """Draw the game object."""
        pass

class EnhancedSnake(GameObject):
    """Enhanced Snake class with better performance and features."""
    
    def __init__(self, config: ConfigManager, event_manager: EventManager):
        self.config = config
        self.event_manager = event_manager
        self.logger = logging.getLogger(__name__)
        
        # Initialize snake properties
        screen_width = self.config.get('display.screen_width', 1280)
        screen_height = self.config.get('display.screen_height', 720)
        block_size = self.config.get('gameplay.snake_block_size', 10)
        
        initial_pos = Position(screen_width // 2, screen_height // 2)
        super().__init__(initial_pos)
        
        self.body = [initial_pos]
        self.direction = Position(1, 0)  # Moving right initially
        self.block_size = block_size
        self.speed = self.config.get('gameplay.initial_snake_speed', 12)
        self.growth_pending = 0
        
        # Performance optimization: cache screen dimensions
        self.screen_width = screen_width
        self.screen_height = screen_height
        
    def turn(self, new_direction: Position) -> None:
        """Change snake direction with improved logic."""
        # Prevent reversing into self
        if len(self.body) > 1:
            if (new_direction.x == -self.direction.x and 
                new_direction.y == -self.direction.y):
                return
        
        self.direction = new_direction
        self.event_manager.emit('snake_turned', {'direction': self.direction})
    
    def move(self) -> None:
        """Move snake with performance optimizations."""
        # Calculate new head position
        head = self.body[0]
        new_head = Position(
            head.x + self.direction.x * self.block_size,
            head.y + self.direction.y * self.block_size
        )
        
        # Screen wrapping if enabled
        if self.config.get('gameplay.enable_screen_wrapping', True):
            new_head.x = new_head.x % self.screen_width
            new_head.y = new_head.y % self.screen_height
        
        # Add new head
        self.body.insert(0, new_head)
        self.position = new_head
        
        # Handle growth
        if self.growth_pending > 0:
            self.growth_pending -= 1
        else:
            # Remove tail if not growing
            self.body.pop()
    
    def grow(self) -> None:
        """Make the snake grow."""
        self.growth_pending += 1
        self.event_manager.emit('snake_grew', {'length': len(self.body) + self.growth_pending})
    
    def check_self_collision(self) -> bool:
        """Check if snake collided with itself."""
        if not self.config.get('gameplay.enable_collision_with_self', True):
            return False
        
        head = self.body[0]
        return any(head == segment for segment in self.body[1:])
    
    def get_length(self) -> int:
        """Get current snake length."""
        return len(self.body) + self.growth_pending
    
    def reset(self) -> None:
        """Reset snake to initial state."""
        initial_pos = Position(self.screen_width // 2, self.screen_height // 2)
        self.body = [initial_pos]
        self.position = initial_pos
        self.direction = Position(1, 0)
        self.speed = self.config.get('gameplay.initial_snake_speed', 12)
        self.growth_pending = 0
        self.logger.info("Snake reset to initial state")
    
    def update(self, dt: float) -> None:
        """Update snake (called every frame)."""
        # Snake movement is handled by game loop timing
        pass
    
    def draw(self, surface: pygame.Surface, color: Tuple[int, int, int]) -> None:
        """Draw snake with performance optimizations."""
        # Batch draw all segments
        rects = []
        for segment in self.body:
            rect = pygame.Rect(segment.x, segment.y, self.block_size, self.block_size)
            rects.append(rect)
        
        # Draw all segments at once
        for rect in rects:
            pygame.draw.rect(surface, color, rect)

class EnhancedFood(GameObject):
    """Enhanced Food class with better collision avoidance."""
    
    def __init__(self, config: ConfigManager, event_manager: EventManager):
        self.config = config
        self.event_manager = event_manager
        self.logger = logging.getLogger(__name__)
        
        self.block_size = self.config.get('gameplay.snake_block_size', 10)
        self.screen_width = self.config.get('display.screen_width', 1280)
        self.screen_height = self.config.get('display.screen_height', 720)
        
        super().__init__(Position(0, 0))
    
    def randomize_position(self, snake: EnhancedSnake, obstacles: List[pygame.Rect]) -> None:
        """Generate new food position avoiding snake and obstacles."""
        max_attempts = 100
        attempts = 0
        
        while attempts < max_attempts:
            x = random.randrange(0, self.screen_width // self.block_size) * self.block_size
            y = random.randrange(0, self.screen_height // self.block_size) * self.block_size
            new_pos = Position(x, y)
            
            # Check collision with snake
            if any(new_pos == segment for segment in snake.body):
                attempts += 1
                continue
            
            # Check collision with obstacles
            food_rect = pygame.Rect(x, y, self.block_size, self.block_size)
            collision = False
            for obstacle in obstacles:
                # Add buffer around obstacles
                inflated_obstacle = obstacle.inflate(2 * self.block_size, 2 * self.block_size)
                if food_rect.colliderect(inflated_obstacle):
                    collision = True
                    break
            
            if not collision:
                self.position = new_pos
                self.event_manager.emit('food_spawned', {'position': self.position})
                return
            
            attempts += 1
        
        # Fallback position if no good position found
        self.position = Position(
            (self.screen_width // 2) // self.block_size * self.block_size,
            (self.screen_height // 2) // self.block_size * self.block_size
        )
        self.logger.warning("Could not find optimal food position, using fallback")
    
    def update(self, dt: float) -> None:
        """Update food (no movement for basic food)."""
        pass
    
    def draw(self, surface: pygame.Surface, color: Tuple[int, int, int]) -> None:
        """Draw food."""
        rect = pygame.Rect(self.position.x, self.position.y, self.block_size, self.block_size)
        pygame.draw.rect(surface, color, rect)

class EnhancedObstacle:
    """Enhanced Obstacle class with better generation."""
    
    def __init__(self, config: ConfigManager, event_manager: EventManager, level: int):
        self.config = config
        self.event_manager = event_manager
        self.logger = logging.getLogger(__name__)
        self.level = level
        self.obstacles = []
        
        self.block_size = self.config.get('gameplay.snake_block_size', 10)
        self.screen_width = self.config.get('display.screen_width', 1280)
        self.screen_height = self.config.get('display.screen_height', 720)
        self.obstacle_width = self.config.get('gameplay.obstacle_width_blocks', 6) * self.block_size
        self.obstacle_height = self.config.get('gameplay.obstacle_height_blocks', 3) * self.block_size
    
    def generate_obstacles(self, snake: EnhancedSnake) -> None:
        """Generate obstacles with improved collision avoidance."""
        self.obstacles.clear()
        base_count = self.config.get('gameplay.obstacle_base_count', 4)
        obstacle_count = self.level * base_count
        
        max_attempts = 50
        
        for _ in range(obstacle_count):
            attempts = 0
            while attempts < max_attempts:
                x = random.randrange(0, (self.screen_width - self.obstacle_width) // self.block_size) * self.block_size
                y = random.randrange(0, (self.screen_height - self.obstacle_height) // self.block_size) * self.block_size
                
                new_obstacle = pygame.Rect(x, y, self.obstacle_width, self.obstacle_height)
                
                # Check collision with snake
                snake_collision = False
                for segment in snake.body:
                    segment_rect = pygame.Rect(segment.x, segment.y, self.block_size, self.block_size)
                    if new_obstacle.colliderect(segment_rect):
                        snake_collision = True
                        break
                
                if snake_collision:
                    attempts += 1
                    continue
                
                # Check collision with existing obstacles
                obstacle_collision = False
                for existing_obstacle in self.obstacles:
                    if new_obstacle.colliderect(existing_obstacle):
                        obstacle_collision = True
                        break
                
                if not obstacle_collision:
                    self.obstacles.append(new_obstacle)
                    break
                
                attempts += 1
        
        self.event_manager.emit('obstacles_generated', {
            'level': self.level,
            'count': len(self.obstacles)
        })
        self.logger.info(f"Generated {len(self.obstacles)} obstacles for level {self.level}")
    
    def check_collision(self, position: Position) -> bool:
        """Check if position collides with any obstacle."""
        test_rect = pygame.Rect(position.x, position.y, self.block_size, self.block_size)
        return any(test_rect.colliderect(obstacle) for obstacle in self.obstacles)
    
    def draw(self, surface: pygame.Surface, color: Tuple[int, int, int]) -> None:
        """Draw all obstacles."""
        for obstacle in self.obstacles:
            pygame.draw.rect(surface, color, obstacle)

# ==============================================================================
# Enhanced Game Engine
# ==============================================================================

class SnakeGameEngine:
    """Main game engine with enhanced architecture."""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
        # Initialize core systems
        self.config = ConfigManager()
        self.settings = SettingsManager()
        self.event_manager = EventManager()
        self.state_manager = GameStateManager(self.event_manager)
        
        # Initialize Pygame
        pygame.init()
        pygame.mixer.init()
        
        # Setup display
        screen_width = self.config.get('display.screen_width', 1280)
        screen_height = self.config.get('display.screen_height', 720)
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        pygame.display.set_caption(self.config.get('display.title', 'Snake Game'))
        
        # Initialize resource manager
        self.resource_manager = ResourceManager(self.config)
        
        # Game objects
        self.snake = EnhancedSnake(self.config, self.event_manager)
        self.food = EnhancedFood(self.config, self.event_manager)
        self.obstacles = None
        
        # Game state
        self.clock = pygame.time.Clock()
        self.level = 1
        self.score = 0
        self.high_score = self._load_high_score()
        self.running = True
        
        # Performance tracking
        self.fps_cap = self.config.get('display.fps_cap', 60)
        self.show_fps = self.settings.get('show_fps', False)
        
        # Setup event listeners
        self._setup_event_listeners()
        
        self.logger.info("Game engine initialized successfully")
    
    def _setup_event_listeners(self) -> None:
        """Setup event system listeners."""
        self.event_manager.subscribe('snake_grew', self._on_snake_grew)
        self.event_manager.subscribe('food_eaten', self._on_food_eaten)
        self.event_manager.subscribe('level_up', self._on_level_up)
        self.event_manager.subscribe('game_over', self._on_game_over)
    
    def _on_snake_grew(self, data) -> None:
        """Handle snake growth event."""
        self.score += 1
        
        # Check for level up
        foods_per_level = self.config.get('gameplay.foods_per_level', 5)
        if self.score % foods_per_level == 0:
            self.event_manager.emit('level_up', {'level': self.level + 1})
    
    def _on_food_eaten(self, data) -> None:
        """Handle food eaten event."""
        self.resource_manager.play_sound('eat')
        self.snake.grow()
        self.food.randomize_position(self.snake, self.obstacles.obstacles if self.obstacles else [])
    
    def _on_level_up(self, data) -> None:
        """Handle level up event."""
        self.level = data['level']
        speed_increment = self.config.get('gameplay.speed_increment', 2)
        self.snake.speed += speed_increment
        self.obstacles = EnhancedObstacle(self.config, self.event_manager, self.level)
        self.obstacles.generate_obstacles(self.snake)
        self.logger.info(f"Level up! Now at level {self.level}")
    
    def _on_game_over(self, data) -> None:
        """Handle game over event."""
        self.resource_manager.play_sound('game_over')
        if self.score > self.high_score:
            self.high_score = self.score
            self._save_high_score()
        self.state_manager.change_state(GameState.GAME_OVER)
    
    def _load_high_score(self) -> int:
        """Load high score from file."""
        try:
            high_score_file = self.config.get('files.high_score_file', 'high_score.txt')
            if os.path.exists(high_score_file):
                with open(high_score_file, 'r') as f:
                    return int(f.read().strip())
        except Exception as e:
            self.logger.error(f"Failed to load high score: {e}")
        return 0
    
    def _save_high_score(self) -> None:
        """Save high score to file."""
        try:
            high_score_file = self.config.get('files.high_score_file', 'high_score.txt')
            with open(high_score_file, 'w') as f:
                f.write(str(self.high_score))
            self.logger.info(f"New high score saved: {self.high_score}")
        except Exception as e:
            self.logger.error(f"Failed to save high score: {e}")
    
    def handle_input(self) -> None:
        """Handle user input with improved key mapping."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return
            
            if event.type == pygame.KEYDOWN:
                # State-specific input handling
                if self.state_manager.is_state(GameState.MENU):
                    self._handle_menu_input(event.key)
                elif self.state_manager.is_state(GameState.PLAYING):
                    self._handle_game_input(event.key)
                elif self.state_manager.is_state(GameState.PAUSED):
                    self._handle_pause_input(event.key)
                elif self.state_manager.is_state(GameState.GAME_OVER):
                    self._handle_game_over_input(event.key)
    
    def _handle_menu_input(self, key) -> None:
        """Handle input in menu state."""
        if key == pygame.K_s:
            self._start_new_game()
        elif key == pygame.K_q:
            self.running = False
    
    def _handle_game_input(self, key) -> None:
        """Handle input during gameplay."""
        if key == pygame.K_p:
            self.state_manager.change_state(GameState.PAUSED)
        elif key in [pygame.K_UP, pygame.K_w]:
            self.snake.turn(Position(0, -1))
        elif key in [pygame.K_DOWN, pygame.K_s]:
            self.snake.turn(Position(0, 1))
        elif key in [pygame.K_LEFT, pygame.K_a]:
            self.snake.turn(Position(-1, 0))
        elif key in [pygame.K_RIGHT, pygame.K_d]:
            self.snake.turn(Position(1, 0))
    
    def _handle_pause_input(self, key) -> None:
        """Handle input in paused state."""
        if key == pygame.K_p:
            self.state_manager.change_state(GameState.PLAYING)
        elif key == pygame.K_q:
            self.state_manager.change_state(GameState.MENU)
    
    def _handle_game_over_input(self, key) -> None:
        """Handle input in game over state."""
        if key == pygame.K_r:
            self._start_new_game()
        elif key == pygame.K_q:
            self.state_manager.change_state(GameState.MENU)
    
    def _start_new_game(self) -> None:
        """Start a new game."""
        self.snake.reset()
        self.level = 1
        self.score = 0
        self.obstacles = EnhancedObstacle(self.config, self.event_manager, self.level)
        self.obstacles.generate_obstacles(self.snake)
        self.food.randomize_position(self.snake, self.obstacles.obstacles)
        self.state_manager.change_state(GameState.PLAYING)
        self.logger.info("New game started")
    
    def update(self, dt: float) -> None:
        """Update game logic."""
        if self.state_manager.is_state(GameState.PLAYING):
            # Move snake
            self.snake.move()
            
            # Check food collision
            if (self.snake.position.x == self.food.position.x and 
                self.snake.position.y == self.food.position.y):
                self.event_manager.emit('food_eaten', {})
            
            # Check collisions
            if (self.snake.check_self_collision() or 
                (self.obstacles and self.obstacles.check_collision(self.snake.position))):
                self.event_manager.emit('game_over', {'score': self.score})
            
            # Update game objects
            self.snake.update(dt)
            self.food.update(dt)
    
    def render(self) -> None:
        """Render the game."""
        if self.state_manager.is_state(GameState.MENU):
            self._render_menu()
        elif self.state_manager.is_state(GameState.PLAYING):
            self._render_game()
        elif self.state_manager.is_state(GameState.PAUSED):
            self._render_pause()
        elif self.state_manager.is_state(GameState.GAME_OVER):
            self._render_game_over()
        
        pygame.display.flip()
    
    def _render_menu(self) -> None:
        """Render main menu."""
        self.screen.fill((0, 0, 0))
        
        title_font = self.resource_manager.get_font('title')
        menu_font = self.resource_manager.get_font('menu')
        
        title_text = title_font.render("Snake Game", True, (255, 255, 255))
        title_rect = title_text.get_rect(center=(self.screen.get_width() // 2, 
                                                 self.screen.get_height() // 2 - 200))
        self.screen.blit(title_text, title_rect)
        
        start_text = menu_font.render("Press S to Start or Q to Quit", True, (255, 255, 255))
        start_rect = start_text.get_rect(center=(self.screen.get_width() // 2, 
                                                self.screen.get_height() // 2))
        self.screen.blit(start_text, start_rect)
        
        high_score_text = menu_font.render(f"High Score: {self.high_score}", True, (255, 255, 255))
        high_score_rect = high_score_text.get_rect(center=(self.screen.get_width() // 2,
                                                          self.screen.get_height() // 2 + 100))
        self.screen.blit(high_score_text, high_score_rect)
    
    def _render_game(self) -> None:
        """Render game state."""
        # Get level colors
        level_colors = self.config.get('colors.levels', [])
        if level_colors and len(level_colors) >= self.level:
            colors = level_colors[(self.level - 1) % len(level_colors)]
            bg_color = tuple(colors['background'])
            snake_color = tuple(colors['snake'])
            obstacle_color = tuple(colors['obstacle'])
            ui_color = tuple(colors['ui'])
            food_color = tuple(colors['food'])
        else:
            # Fallback colors
            bg_color = (144, 238, 144)
            snake_color = (255, 0, 0)
            obstacle_color = (255, 255, 255)
            ui_color = (0, 0, 0)
            food_color = (0, 0, 0)
        
        # Fill background
        self.screen.fill(bg_color)
        
        # Draw grid if enabled
        if self.settings.get('show_grid', True):
            self._draw_grid(ui_color)
        
        # Draw game objects
        self.snake.draw(self.screen, snake_color)
        self.food.draw(self.screen, food_color)
        if self.obstacles:
            self.obstacles.draw(self.screen, obstacle_color)
        
        # Draw UI
        self._draw_ui(ui_color)
    
    def _render_pause(self) -> None:
        """Render pause state."""
        self._render_game()  # Draw game first
        
        # Draw pause overlay
        pause_font = self.resource_manager.get_font('menu')
        pause_text = pause_font.render("PAUSED - Press P to Resume", True, (255, 255, 255))
        pause_rect = pause_text.get_rect(center=(self.screen.get_width() // 2,
                                                self.screen.get_height() // 2))
        
        # Semi-transparent overlay
        overlay = pygame.Surface((self.screen.get_width(), self.screen.get_height()))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        self.screen.blit(pause_text, pause_rect)
    
    def _render_game_over(self) -> None:
        """Render game over state."""
        self.screen.fill((0, 0, 0))
        
        menu_font = self.resource_manager.get_font('menu')
        
        game_over_text = menu_font.render("GAME OVER!", True, (255, 0, 0))
        game_over_rect = game_over_text.get_rect(center=(self.screen.get_width() // 2,
                                                        self.screen.get_height() // 2 - 100))
        self.screen.blit(game_over_text, game_over_rect)
        
        score_text = menu_font.render(f"Score: {self.score}  High Score: {self.high_score}", 
                                     True, (255, 255, 255))
        score_rect = score_text.get_rect(center=(self.screen.get_width() // 2,
                                                self.screen.get_height() // 2))
        self.screen.blit(score_text, score_rect)
        
        restart_text = menu_font.render("Press R to Restart or Q for Menu", True, (255, 255, 255))
        restart_rect = restart_text.get_rect(center=(self.screen.get_width() // 2,
                                                    self.screen.get_height() // 2 + 100))
        self.screen.blit(restart_text, restart_rect)
    
    def _draw_grid(self, color) -> None:
        """Draw game grid."""
        block_size = self.config.get('gameplay.snake_block_size', 10)
        for x in range(0, self.screen.get_width(), block_size):
            pygame.draw.line(self.screen, color, (x, 0), (x, self.screen.get_height()))
        for y in range(0, self.screen.get_height(), block_size):
            pygame.draw.line(self.screen, color, (0, y), (self.screen.get_width(), y))
    
    def _draw_ui(self, color) -> None:
        """Draw game UI."""
        font = self.resource_manager.get_font('default')
        
        # Score and high score
        score_text = font.render(f"Score: {self.score}  High Score: {self.high_score}", 
                                True, color)
        self.screen.blit(score_text, (10, 10))
        
        # Level and speed
        speed_text = font.render(f"Level: {self.level}  Speed: {self.snake.speed}", 
                                True, color)
        text_rect = speed_text.get_rect()
        text_rect.topright = (self.screen.get_width() - 10, 10)
        self.screen.blit(speed_text, text_rect)
        
        # FPS if enabled
        if self.show_fps:
            fps = self.clock.get_fps()
            fps_text = font.render(f"FPS: {fps:.1f}", True, color)
            fps_rect = fps_text.get_rect()
            fps_rect.topleft = (10, 50)
            self.screen.blit(fps_text, fps_rect)
    
    def run(self) -> None:
        """Main game loop."""
        self.logger.info("Starting game loop")
        
        try:
            while self.running:
                dt = self.clock.tick(self.fps_cap) / 1000.0  # Delta time in seconds
                
                # Handle input
                self.handle_input()
                
                # Update game logic (at snake speed for movement)
                if self.state_manager.is_state(GameState.PLAYING):
                    # Control snake movement speed
                    if hasattr(self, '_last_move_time'):
                        current_time = pygame.time.get_ticks()
                        move_interval = 1000 // self.snake.speed  # ms between moves
                        if current_time - self._last_move_time >= move_interval:
                            self.update(dt)
                            self._last_move_time = current_time
                    else:
                        self._last_move_time = pygame.time.get_ticks()
                        self.update(dt)
                
                # Render
                self.render()
                
        except Exception as e:
            self.logger.error(f"Fatal error in game loop: {e}")
            self.logger.error(traceback.format_exc())
        finally:
            self._cleanup()
    
    def _cleanup(self) -> None:
        """Cleanup resources."""
        self.logger.info("Cleaning up resources")
        pygame.quit()

# ==============================================================================
# Entry Point
# ==============================================================================

def main():
    """Main entry point."""
    try:
        # Setup logging first
        setup_logging()
        
        # Create and run game
        game = SnakeGameEngine()
        game.run()
        
    except Exception as e:
        logging.error(f"Failed to start game: {e}")
        logging.error(traceback.format_exc())
        input("Press Enter to exit...")
        sys.exit(1)

if __name__ == "__main__":
    main()
