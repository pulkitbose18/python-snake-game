# Changelog

## v1.0.0 - Initial Version

- The project started with four different Python files implementing the Snake game: `game.py`, `game_proto_.py`, `game_final.py`, and `tempCodeRunnerFile.py`.
- After analyzing the files, `game_final.py` was chosen as the base for further development due to its more advanced features.

### Comparison of Initial Files

- **`game.py`**: A very basic implementation of the Snake game with the following limitations:
    - No high score system.
    - No obstacles.
    - No levels or increasing difficulty.
    - A simple game over screen.

- **`game_proto_.py` and `game_final.py`**: These files were more advanced and very similar to each other. They included features that were missing in `game.py`, such as:
    - A high score system that saves the high score to a file.
    - Obstacles that the snake must avoid.
    - A leveling system that increases the snake's speed and the number of obstacles.
    - A more detailed game over screen.
    - A grid-based background.

- **`tempCodeRunnerFile.py`**: This file had a unique cheat code system but was not as well-structured as `game_final.py`.

## v1.1.0 - Bug Fixes

- Fixed a critical bug that caused a stack overflow due to a recursive `game_loop()` call when restarting the game.
- Fixed an issue where the food could spawn on the snake's body, making it impossible to eat.
- Fixed a major bug where the game would not end if the snake collided with itself.
- Simplified the game over and restart logic.

## v1.2.0 - New Features

- Added a start menu with "Start Game" and "Quit" options.
- Implemented a pause functionality that allows the player to pause and resume the game.
- Added sound effects for eating food and for game over.

## v1.3.0 - OOP Refactoring and Readability

- Refactored the entire codebase to use Object-Oriented Programming (OOP) principles.
- Created `Snake`, `Food`, and `Obstacle` classes to make the code more organized, reusable, and easier to maintain.
- Added extensive comments to the code to improve readability and understanding.
- Renamed variables to be more descriptive.

## v1.4.0 - Visual and Gameplay Improvements

- Implemented dynamic color changes for the background, snake, and obstacles with every increasing level.
- Increased the number of fruits required to level up from 2 to 5 to make the levels longer and more challenging.

## v1.5.0 - Bug Fixes and Improvements (14 August 2025)

- Fixed sound file loading by using absolute paths, resolving `FileNotFoundError`.
- Improved `Snake.turn` logic to prevent immediate reversal.
- Ensured `Food` spawns only in unoccupied locations, avoiding snake and obstacles.
- Enhanced `Obstacle.generate_obstacles` to prevent spawning on snake or other obstacles, and ensured consistent sizing with `SNAKE_BLOCK_SIZE`.
- Refactored `game_loop` for cleaner game restarts and improved flow after game over.
- Corrected `game_over_sound` file extension from `.wav` to `.mp3`.
- Ensured displayed high score updates in real-time during gameplay.
- Improved error logging to include full traceback information.
- Defined constants for obstacle dimensions to eliminate 'magic numbers'.
- Made UI elements (score, speed, grid) visible on light backgrounds by making UI color dynamic.
- Used integer division for snake's initial position to prevent floating-point coordinate issues.
- Defined a `FOOD_COLOR` constant and used it for better contrast.
- Dynamically centered UI text in start and game-over screens using `get_rect()`.
- Added a small delay after the start menu to prevent input bleed-through.

## v1.6.0 - Technical Improvements & Enhanced Architecture (19 August 2025)

### 🏗️ **Major Architecture Overhaul**
- **Complete Code Restructure**: Refactored entire codebase with advanced OOP patterns and design principles
- **Game State Management**: Implemented proper state machine for menu/playing/paused/game_over transitions
- **Event System**: Added decoupled event handling system for better component communication
- **Configuration Management**: Externalized all game settings to JSON configuration files
- **Resource Management**: Centralized asset loading and management system

### 🔧 **Technical Enhancements**
- **Settings Manager**: User preferences system with persistent storage
- **Enhanced Logging**: Improved logging with better formatting and error handling
- **Performance Optimizations**: 
  - Optimized collision detection algorithms
  - Batch rendering for improved performance
  - Efficient memory management with object pooling concepts
  - Delta time-based updates for consistent gameplay
- **Type Safety**: Added comprehensive type hints throughout the codebase
- **Error Handling**: Robust exception handling and recovery mechanisms

### 🎮 **Game Engine Improvements**
- **Modular Architecture**: Abstract base classes for game objects
- **Position System**: Dedicated Position dataclass for better coordinate handling
- **Enhanced Game Objects**: 
  - Improved Snake class with better movement logic
  - Enhanced Food placement with smarter collision avoidance
  - Advanced Obstacle generation with configurable parameters
- **FPS Management**: Configurable frame rate cap and performance monitoring

### 📁 **New Files Added**
- `config.json`: Comprehensive game configuration file
- `game_enhanced.py`: New enhanced game engine with improved architecture
- `user_settings.json`: User preferences and settings (auto-generated)

### 🎨 **User Experience**
- **Improved UI**: Better text positioning and visual feedback
- **Enhanced Controls**: More responsive input handling with state-aware processing
- **Better Visual Feedback**: Semi-transparent pause overlay and improved game over screen
- **Configurable Options**: Grid display, FPS counter, and audio settings

### 📈 **Code Quality**
- **Documentation**: Comprehensive docstrings and code comments
- **Code Organization**: Clear separation of concerns with dedicated managers
- **Maintainability**: Easier to extend and modify with modular design
- **Testing Ready**: Architecture designed for easier unit testing

### 🔄 **Migration Path**
- Original `game_final.py` remains unchanged for compatibility
- New `game_enhanced.py` provides all improvements while maintaining feature parity
- Configuration files allow easy customization without code changes
