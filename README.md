# Asteroid game!
Writen in python following the [boot.dev](http://boot.dev) course. Improvements listed bellow for extending the project.

# Setup
This project uses python 3.13 and [uv](https://docs.astral.sh/uv/getting-started/installation/) for running the environment.

1. Setting up uv and naming it as the game:
```
uv init asteroids-game
```
2. Specify the python version
```
uv python pin 3.13
```
3. Create and activate the virtual environment:
```
uv venv
source .venv/bin/activate
```
4. Add the pygame library
```
uv add pygame==2.6.1
```
5. Ensure pygame is installed
```
uv run -m pygame
```

# Play the game
For playing the game run `uv run main.py` and the game screen should appear. Curretnly the game ends when you hit an asteroid but running `ctrl + c` in the terminal would shutdown the game.

# Extending the Project

[] Add a scoring system  
[] Implement multiple lives and respawning  
[] Add an explosion effect for the asteroids  
[] Add acceleration to the player movement  
[] Make the objects wrap around the screen instead of disappearing  
[] Add a background image  
[] Create different weapon types  
[] Make the asteroids lumpy instead of perfectly round  
[] Make the ship have a triangular hit box instead of a circular one  
[] Add a shield power-up  
[] Add a speed power-up  
[] Add bombs that can be dropped  
