# 🐍 Python Snake Game

A modern implementation of the classic Snake game built with Python and Pygame, featuring progressive difficulty, dynamic obstacles, and immersive audio-visual experience.

![Python](https://img.shields.io/badge/python-v3.7+-blue.svg)
![Pygame](https://img.shields.io/badge/pygame-2.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Status](https://img.shields.io/badge/status-stable-brightgreen.svg)

## 🎮 Features

### Core Gameplay
- **Classic Snake Mechanics**: Control the snake to eat food and grow longer
- **Progressive Difficulty**: 5 levels with increasing speed and challenge
- **Dynamic Obstacles**: Level-based obstacle generation that increases complexity
- **Screen Wrapping**: Snake wraps around screen edges for continuous gameplay
- **Collision Detection**: Precise collision detection with self, obstacles, and boundaries

### Visual & Audio Experience  
- **Dynamic Color Themes**: Each level features unique color schemes
- **Grid-based Interface**: Clean, retro-style grid layout
- **Sound Effects**: Audio feedback for eating food and game over events
- **Real-time UI**: Live score, speed, and level indicators

### Game Controls & Features
- **Flexible Controls**: Arrow keys or WASD movement
- **Pause/Resume**: Press 'P' to pause the game anytime  
- **Start Menu**: Professional start screen with game options
- **High Score System**: Persistent high score tracking across sessions
- **Comprehensive Logging**: Game events logged for debugging and analytics

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the repository**:
   ```bash
   git clone <repository-url>
   cd python-snake-game
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   Or install Pygame directly:
   ```bash
   pip install pygame
   ```

3. **Run the game**:
   
   **Original Version (Stable):**
   ```bash
   python game_final.py
   ```
   
   **Enhanced Version (v1.6.0 with Advanced Architecture):**
   ```bash
   python game_enhanced.py
   ```

## 🎯 How to Play

### Objective
Control the snake to eat food and grow as long as possible while avoiding obstacles and your own tail.

### Controls
| Key | Action |
|-----|--------|
| **Arrow Keys** or **WASD** | Move snake (Up/Down/Left/Right) |
| **P** | Pause/Resume game |
| **S** | Start game (from menu) |
| **Q** | Quit game (from menu) |

### Gameplay Mechanics
- **Eating Food**: Each food item increases snake length by 1 and score by 1
- **Leveling Up**: Every 5 food items advances to the next level
- **Speed Increase**: Snake speed increases with each level
- **Obstacles**: New obstacles spawn with each level (4 × level number)
- **Game Over**: Collision with self or obstacles ends the game

### Scoring System
- **Base Score**: 1 point per food item eaten
- **High Score**: Automatically saved and displayed
- **Level Progression**: Visible level indicator with speed display

## 🏗️ Project Structure

```
python-snake-game/
├── game_final.py           # Original stable game version
├── game_enhanced.py        # Enhanced game with advanced architecture
├── config.json            # Game configuration settings
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
├── CHANGELOG.md           # Version history
├── test_game_final.py     # Unit tests
├── high_score.txt         # Persistent high score storage
├── user_settings.json     # User preferences (auto-generated)
├── snake_game.log         # Game event logs
├── eat.wav               # Food consumption sound
├── game_over.mp3         # Game over sound
└── __pycache__/          # Python cache files
```

## 🧩 Architecture

### 🎮 **Dual Architecture System**
The project now features two game implementations:
- **`game_final.py`**: Original stable version with proven reliability
- **`game_enhanced.py`**: New advanced architecture with enterprise-level design patterns

### 🏗️ **Enhanced Architecture (v1.6.0)**

#### **Core Management Systems**
- **`ConfigManager`**: JSON-based configuration management with dot notation access
- **`SettingsManager`**: User preferences with persistent storage
- **`ResourceManager`**: Centralized asset loading and management
- **`EventManager`**: Decoupled pub/sub event system
- **`GameStateManager`**: Proper state machine with validated transitions

#### **Game Engine**
- **`SnakeGameEngine`**: Main game engine with enhanced architecture
- **Abstract Base Classes**: `GameObject` for consistent game object interface
- **Enhanced Game Objects**: 
  - `EnhancedSnake`: Performance-optimized with advanced movement logic
  - `EnhancedFood`: Smart positioning with collision avoidance
  - `EnhancedObstacle`: Configurable generation with level scaling

#### **Data Structures**
- **`Position`**: Dataclass for coordinate management with operator overloading
- **`GameState`**: Enum-based state management for type safety
- **Type Hints**: Comprehensive typing throughout the codebase

### 🔧 **Technical Features**
- **Performance Optimizations**: Delta time updates, batch rendering, optimized collision detection
- **Error Handling**: Robust exception handling with graceful degradation
- **Logging**: Enhanced logging with structured formatting and multiple handlers
- **Configuration**: External JSON files for easy customization without code changes
- **Extensibility**: Modular design for easy feature additions

## 🧪 Testing

Run the comprehensive test suite:
```bash
pytest test_game_final.py -v
```

### Test Coverage
- Snake class functionality (movement, collision, reset)
- Food positioning and collision avoidance
- Obstacle generation and collision detection  
- High score persistence system
- Core game mechanics validation

## 🔧 Development

### Running in Development Mode
```bash
python game_final.py
```

### Code Style
- Object-oriented design with clear separation of concerns
- Comprehensive documentation and comments
- Consistent naming conventions
- Error handling and logging best practices

### Adding Features
The modular architecture makes it easy to extend:
1. **New Game Objects**: Inherit from base patterns established by existing classes
2. **Visual Themes**: Extend the `LEVEL_COLORS` system
3. **Audio**: Add new sounds to the audio loading system
4. **Game Modes**: Implement new modes in the main game loop

## 🎨 Customization

### Visual Customization
- **Colors**: Modify `LEVEL_COLORS` array in `game_final.py`
- **Screen Size**: Adjust `SCREEN_WIDTH` and `SCREEN_HEIGHT` constants
- **Snake Size**: Change `SNAKE_BLOCK_SIZE` for different snake dimensions
- **Grid Appearance**: Customize grid drawing in `draw_grid()` function

### Gameplay Customization  
- **Difficulty**: Adjust `INITIAL_SNAKE_SPEED` and speed increment values
- **Obstacles**: Modify obstacle generation parameters in `Obstacle` class
- **Leveling**: Change foods per level in the level-up condition
- **Screen Wrapping**: Disable by modifying the wrapping logic in `Snake.move()`

## 📋 System Requirements

### Minimum Requirements
- **OS**: Windows 7+, macOS 10.9+, or Linux
- **Python**: 3.7 or higher  
- **RAM**: 512 MB
- **Storage**: 50 MB free space
- **Display**: 1280×720 resolution support

### Recommended
- **Python**: 3.9 or higher
- **RAM**: 1 GB or more
- **Audio**: Sound card for audio effects

## 🐛 Troubleshooting

### Common Issues

**Sound Not Working**
- Ensure `eat.wav` and `game_over.mp3` files are present
- Check audio drivers and system volume
- Game will run without sound if files are missing

**Performance Issues**  
- Close other applications to free up resources
- Ensure Python and Pygame are up to date
- Check system meets minimum requirements

**Game Not Starting**
- Verify Python 3.7+ is installed: `python --version`
- Ensure Pygame is installed: `pip show pygame`
- Check for error messages in console output

## 📈 Version History

See [CHANGELOG.md](CHANGELOG.md) for detailed version history and updates.

### Current Version: v1.6.0
- **Major Architecture Overhaul**: Complete code restructure with advanced design patterns
- **State Management System**: Proper game state machine implementation
- **Configuration Management**: External JSON configuration files
- **Resource & Event Management**: Centralized systems for better maintainability
- **Performance Optimizations**: Enhanced collision detection and rendering
- **Type Safety**: Comprehensive type hints throughout codebase

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes with tests
4. Run the test suite: `pytest`
5. Submit a pull request with detailed description

### Development Guidelines
- Follow existing code style and patterns
- Add tests for new functionality
- Update documentation as needed
- Ensure backward compatibility

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Pygame](https://www.pygame.org/) - Python game development library
- Inspired by the classic Snake game from Nokia phones
- Sound effects from [Freesound](https://freesound.org/) community
- Testing framework powered by [pytest](https://pytest.org/)

## 📞 Support

If you encounter issues or have questions:
- Check the troubleshooting section above
- Review existing issues in the project repository
- Create a new issue with detailed description and system information

---

**Made with ❤️ and Python** | **Happy Gaming! 🎮**
