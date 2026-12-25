# Maze Solving Game

**Chaitanya Shukla** · Registration number: 26BDS0119

A maze game in Python. You load a maze from a text file and walk to the goal in as few steps as possible. The game finds the shortest path with Breadth First Search, compares your steps with it, and can show it to you. Open edges are tunnels, like in Pac-Man.

**Tools:** Python, pygame-ce, pytest

My second big self-made CSE project, and also my final project for Harvard's CS50P.

<img width="1279" height="799" alt="gameplay" src="https://github.com/user-attachments/assets/1d604ff6-4f1d-473d-89ae-267b55ef010d" />

## What is it

A maze game made with pygame where you load a .txt file made of # and spaces to form a maze. The start is marked by 'S' and the goal by 'G' (see the sample map.txt).
The game draws the maze in a pygame window and you control a player that has to walk to the Goal in the shortest path possible. The shortest path is calculated using BFS (Breadth First Search) and your score is compared to it. If you can't find it after a few tries, you can reveal the shortest path too.

Edges that are left open act as tunnels connected to the opposite side, inspired by Pac-Man.

## How to run

```
pip install -r requirements.txt
python project.py
```

Then type the name of a map file, like `map.txt`, or make your own in notepad.
**You will need to left click on the window once the pygame window appears to actually select the pygame window and pass inputs into it from then onwards.**

Controls:
- WASD / Arrow keys: move
- I: reveal the shortest path
- R: retry (after reaching the goal)
- Esc: exit

Making a map:
- `#` = wall
- `S` = start
- `G` = goal
- space = empty path
- While designing a custom map, please make the entire map in the shape of a Rectangle/square of the same size. Several differently sized rectangular shapes like flasks will not be processed by map_reader.

Sample map.txt:

```
############## ###########
#S                       #
#####  #    #  #     #   #
#   # ######## #######   #
# ###  #             ##  #
#   #  ####### #######   #
#                       G#
############## ###########
```

The gap in the top and bottom wall is a tunnel. Fun part: the shortest path here actually goes through the tunnel (26 steps) instead of the obvious way along the right side (28 steps).

Sample map2.txt:

```
#################################
#S      #       #       #       #
# ### # # # ### # ### # # # ### #
#     # # # #   #   # # # #     #
####### # # # # # # # # # #######
#     # #   # #   # #   # #     #
# ### # # # # ##### # # # # ### #
    # # # # #   #   # # # # #    
# # # # # # ### # ### # # # # # #
# # #   #   #       #   #   # # #
# # ##### # # ##### # # ##### # #
# #     # # #   #   # # #     # #
# # # # # # ### # ### # # # # # #
#   # #                   # #   #
# ### ######### # ######### ### #
#               #              G#
#################################
```

## How it works

project.py is split into 6 regions:

**Classes:** the Maze class, which stores the map, start, goal and the shortest path.

**Load File:** map_reader converts the .txt file into a list of lists of 1s and 0s (1 is wall, 0 is empty) and finds the start and goal. It also removes any extra empty lines at the top and bottom.

**BFS:** get_neighbours and BFS find the shortest path. BFS starts from S, goes to its neighbours, then to their neighbours, and slowly outward till it reaches the goal. I pictured it as pouring water into the maze from the start, and the shortest path is whichever way the water reaches the Goal first. get_neighbours gives up to 4 open neighbours of a cell (and wraps around for tunnels), and BFS filters out the ones already explored. Every cell remembers which cell the water came from, so once the goal is reached the path is made in reverse, like a reverse gartic phone.

**Player:** keeps track of the player's position, trail and steps, whether it can move, and whether it has won.

**Display:** draws the maze, start, goal, the player and the shortest path after I is pressed.

**Pygame:** window_run makes the screen and sends key presses to the player and display, while main asks for the file and starts everything.

## Design choices

1. Walls are thin lines instead of full blocks, since full blocks covered most of the screen and made the maze hard to actually look at and analyse.
2. BFS uses a deque with .popleft() instead of a list with .pop(0), since on bigger maps .pop(0) has to shift every single element and causes lag.
3. Player positions are stored as tuples, not lists. Appending the list itself meant every step in the path pointed to the same list, so the path looked like [[1,1],[3,1],[3,1],[3,1]...] instead of [[1,1],[2,1],[3,1]...]. Making it a tuple saves a separate copy of each step.
4. The hint line skips tunnel jumps, otherwise it draws a line across the whole map.
5. pygame-ce instead of normal pygame, because it supports \n in text for the victory screen.

## Testing

```
pytest test_project.py
```

Tests cover map_reader, get_neighbours and BFS, since the rest is pygame stuff that's hard to test on its own. They check the start/goal positions, the map size, neighbours (including through a tunnel), and that BFS finds the 26-step tunnel path instead of the obvious 28-step one.

## Files

- `project.py`: the game
- `test_project.py`: tests
- `map.txt`: my sample map with a tunnel
- `map2.txt`: a bigger extra map with side tunnels
- `requirements.txt`: pygame-ce, pytest

## Planned next

- Random maze generator
- BFS vs DFS vs A* race
