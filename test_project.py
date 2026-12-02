import pytest
from project import  map_reader, get_neighbours, BFS

t_map='map.txt'
maze=map_reader(t_map)
def test_map_reader():
    assert maze.start==(1,1)
    assert maze.goal==(6,24)
    assert len(maze.map)==8
    assert len(maze.map[0])==26

def test_get_neighbours():
    neighbours=get_neighbours(maze.map,(1,1))
    assert len(neighbours)==1
    neighbours=get_neighbours(maze.map,(6,14))
    assert len(neighbours)==4

def test_BFS():
    path=BFS(maze)
    assert len(path)-1==26
    assert path[0]==(1,1)
    assert path[-1]==(6,24)