import pygame as pg
from collections import deque
#region -------------------classes---------------

class Maze:
    def __init__(self,map,start,goal,shortest_path=0):
        self.map=map
        self.start=start
        self.goal=goal
        self.s_path=shortest_path
#endregion

#region -----------load file ----------------

# reads the .txt file to generate the binary map
def map_reader(f_loc):     
    xs=ys=xg=yg=None                    #None as, 0 is a valid position and, it can go negative at bottom unlike None
    with open (f_loc,'r') as file:
        matrix=[]
        for y,line in enumerate(file):
            row=[]
            line=line.strip('\n')               #\n strip as empty spaces and tunnels may get removed due to normal strip
            for x,char in enumerate(line):
                if char=='#':
                    row.append(1)
                elif char.lower()=='s':
                    xs,ys=x,y
                    row.append(0)
                elif char.lower()=='g':
                    xg,yg=x,y
                    row.append(0)
                else:
                    row.append(0)
            matrix.append(row)
    while matrix and matrix[-1]==[]:
        matrix.pop()
        
    while matrix and matrix[0]==[]:
        matrix.pop(0)
        if not yg==None and not ys==None:
            yg-=1                               #move up the y positions of start n goal since blank lines at top are being removed
            ys-=1
    if not matrix:
        raise FileNotFoundError
    if len({len(row) for row in matrix})>1:
        raise ValueError("The map's outer boundary is not rectangular in shape. Please make a valid map that has a single rectangular border(spaces for tunnels are allowed).")
    if yg==xg==None or ys==xs==None:
        raise ValueError('You have not chosen a proper start and a goal point, please try again.')

    return Maze(matrix,(ys,xs),(yg,xg))
#endregion       

#region---------BFS solver---------------

def get_neighbours(b_map,cell):
    neighbours=[]
    lx=len(b_map[0])
    ly=len(b_map)
    #up
    r=(cell[0]-1)%ly            #modulo to wrap around empty tunnels in map
    if b_map[r][cell[1]]==0:
        neighbours.append((r,cell[1]))          #appends coords of neighbours into the list to be returned
    #down
    r=(cell[0]+1)%ly
    if b_map[r][cell[1]]==0:
        neighbours.append((r,cell[1]))
    #right
    c=(cell[1]+1)%lx
    if b_map[cell[0]][c]==0:
        neighbours.append((cell[0],c))
    #left
    c=(cell[1]-1)%lx
    if b_map[cell[0]][c]==0:
        neighbours.append((cell[0],c))

    return neighbours

#Breadth First Search to find shortest path
def BFS(maze):
    f=False
    b_map=maze.map
    start=maze.start
    goal=maze.goal
    wet_cells=dict()                 #the cells that have atleast been touched by the programme once. they may need to be checked later or have been checked ,just cells where the water can reach[prevents double counting]
    to_check=deque([start])         #the ones needed to be checked in future and it is deque- double ended queue so that i can later use .popleft() as .pop(0) gets laggy in long lists as it individuall changes index of each element
    wet_cells[start]=(None)
    while to_check and not f:
        cell=to_check.popleft()   #pop(0) to get the oldest cell out from to_check and see if it is the goal or not but it is bad for long lists, so popleft() used to do same task, but it isnt for lists so convert to_check into deque
        if cell==goal:                  #oldest cell's checked 1st since start from 'start' cell n move 2 goal so we've 2 clear the oldest cell 1st instead of newest
            f=True
            break
        for x in get_neighbours(b_map,cell):
            if x not in wet_cells:
                to_check.append(x)
                wet_cells[x]=(cell)         #this stores the info that from whom had the algorithm(water) come from. x got wet FROM cell
    if f:
        source=wet_cells.get(goal)
        path=[goal]
        while not source==None:
            path.append(source)
            source=(wet_cells.get(source))
        path.reverse()
    else:
        return None
    return path
#endregion

#region----------------player--------------

class Player:
    def __init__(self,start):
        self.path=[start]
        self.pos=list(self.path[-1])            # since pos is just the last element of path and they update together too in move

    def move(self,maze,direcn):
        b_map=maze.map
        lx=len(b_map[0])
        ly=len(b_map)
        step_x=(self.pos[1] + direcn[1]) % lx       #only modulo'ing  direcn wont work since its like: for 12 hr clock, 11 + (3%12)=14 which is wrong
        step_y=(self.pos[0] + direcn[0]) % ly       # you have to do (11+3)%12 = 14%12=2 which is correct answer
        if self.movability(maze,step_x,step_y):
            self.pos[1]=step_x
            self.pos[0]=step_y
            self.path.append(tuple(self.pos))     #tuple, as if you do normal self.pos then python will look at new step and forget the old one
         #when path asks for self.pos, it will see the new one instead of the old one and the old val wont get written, but making it a tuple, hands path a new copy every step

    def handle_key(self,key,maze):
        if key==pg.K_w or key==pg.K_UP:
            self.move(maze,(-1,0))
        if key==pg.K_s or key==pg.K_DOWN:
             self.move(maze,(1,0))
        if key==pg.K_a or key==pg.K_LEFT:
             self.move(maze,(0,-1))
        if key==pg.K_d or key==pg.K_RIGHT:
             self.move(maze,(0,1))
    def movability(self,maze,step_x,step_y):
        b_map=maze.map
        new_pos=[step_x,step_y]
        if b_map[new_pos[1]][new_pos[0]]==0:
            return True
        else:
            return False
    def victory(self,maze,revealed):
        if self.pos==list(maze.goal):
            player_p_len=len(self.path)-1     # -1 since path also considers start as an element so it will have 1 extra step
            if player_p_len==len(maze.s_path)-1:
                if revealed:
                    return [True,f"You have Won!\nYou took {player_p_len} steps to reach the end,\n which is the shortest possible path!!(Hint Used)"]
                else:  
                    return [True,f"You have Won!\nYou took {player_p_len} steps to reach the end,\n which is the shortest possible path!!"]
            else:
                if revealed:
                    return [True,f"You have Won!\nYou took {player_p_len} steps to reach the end.\nThe shortest possible path's length was\n {len(maze.s_path)-1} steps.(Hint Used)"]
                else:
                    return [True,f"You have Won!\nYou took {player_p_len} steps to reach the end.\nThe shortest possible path's length was\n {len(maze.s_path)-1} steps."]
        return [False,None]

#endregion

#region---------------display----------------

def horizontal_draw(screen, i, j, b_map, lx, x_offset, y_offset, cell_dim):# draw horizontal lines
    if i<lx and b_map[j][i+1]==1 :
        pg.draw.rect(screen,(255,255,255), ((i)* cell_dim + x_offset, (j) * cell_dim + y_offset, cell_dim,2))

def vertical_draw(screen, i, j, b_map,ly, x_offset, y_offset, cell_dim):#draw veritcal lines
    if j<ly and b_map[j+1][i]==1 :
        pg.draw.rect(screen,(255,255,255), ((i)* cell_dim + x_offset, (j) * cell_dim + y_offset, 2,cell_dim))         

def draw_player(screen,player, x_offset, y_offset, cell_dim):    
    for path in player.path[:-1]:           #draws positions of playe on all pts of path EXCEPT last one
        pg.draw.circle(screen,(50,0,200), ((path[1]*cell_dim + x_offset, path[0]*cell_dim + y_offset)), cell_dim//5)
    current_pos=player.path[-1]             # current pos is just last element of path
    pg.draw.circle(screen, (55,200,255),((current_pos[1]*cell_dim + x_offset, current_pos[0]*cell_dim + y_offset)), 
                   cell_dim//3)
        
#display the maze from generated hashmap
def display_grid(maze,screen,player,revealed,revfont):
    b_map=maze.map
    start=maze.start
    goal=maze.goal 
    lx=len(b_map[0])-1                  # -1 due to leave margin, and so that edges dont go off screen, 
    ly=len(b_map)-1                     #and since lx is supposed to be length, and len() ans would give no. of pts instead
    W=screen.get_width()
    H=screen.get_height()
    cell_dim=min((W//lx)-1,(H//ly)-1)    #take the smaller once, since if you choose the avg or larger one, the smaller of W//lx or H//ly
    x_offset=(W-(lx*cell_dim))//2     # can get put out of the screen. and the -1 is for the maze borders not being on screen boreders making em invis
    y_offset=(H-(ly*cell_dim))//2
    #draw start
    ys=start[0]
    xs=start[1]         
    pg.draw.circle(screen, (0, 128, 0), (((xs)* cell_dim + x_offset), ((ys) * cell_dim + y_offset)),cell_dim//2)
    # draw goal
    yg=goal[0]
    xg=goal[1]
    pg.draw.circle(screen, (120, 6, 6),( ((xg)* cell_dim + x_offset), ((yg) * cell_dim + y_offset)),cell_dim//2)
    
    for j,row in enumerate(b_map):
        for i,point in enumerate(row):
            if point==1:        
                vertical_draw(screen,i,j,b_map,ly,x_offset,y_offset,cell_dim)
                horizontal_draw(screen,i,j,b_map,lx,x_offset,y_offset,cell_dim)
    
    draw_player(screen,player, x_offset, y_offset, cell_dim)
    if not revealed:
        reveal_msg=revfont.render('Press "I" to reveal the shortest path', True, (246,211,26))
        screen.blit(reveal_msg,(600,20))
    else:
        reveal_path(maze,screen,x_offset,y_offset,cell_dim)

def reveal_path(maze,screen,x_offset,y_offset,cell_dim):
    path=maze.s_path
    for num in range(len(maze.s_path)-1):
        a=path[num]
        b=path[num+1]
        if abs(a[1]-b[1]) + abs(a[0]-b[0])==1:          #since tunnels wont have this, and this is to prevent path line from going across the map
            pg.draw.line(screen,(202,176,40), (a[1] * cell_dim+x_offset, a[0]  * cell_dim+ y_offset), 
                        (b[1] * cell_dim+x_offset, b[0] * cell_dim+ y_offset), 1)        

def draw_victory_screen(screen,message,esc,retry,vfont):
    W=screen.get_width()
    H=screen.get_height()
    #win
    win=vfont.render(message, True, (36,208,40))
    screen.fill((0,0,0))
    screen.blit(win,(W//8,H//3))
    screen.blit(retry,(W//9,3*H//4))
    screen.blit(esc,(5*W//9,3*H//4))

#endregion

#region -----------------pygame-------------------

#initalise the screen and key functions
def window_run(maze):
    pg.init()
    pg.key.set_repeat(200,80)
    running=True
    screen=pg.display.set_mode((0,0), pg.FULLSCREEN) #screen of fullscreen, you cant put this inside the while loop since it generates and throws away a screen 144times/sec which will cause flashing
    #exit
    efont=pg.font.SysFont('timesnewroman', 30)                   #generate a times new roman font(it isnt in while loop since that will gen the font every loop)
    esc=efont.render('Press Escape to exit.', True,(231,15,18)) 
    #win
    vfont=pg.font.SysFont('comicsansms',40)
    #retry
    rfont=pg.font.SysFont('timesnewroman',30)
    retry=rfont.render('Try a different path by pressing\n the "R" key to Retry!!', True, (188,112,21))
    #reveal path
    revfont=pg.font.SysFont('arial',30)
    clock=pg.time.Clock()
    player=Player(maze.start)       #player made here and not inside loop so that you dont get 120 players/sec
    won=False
    revealed=False
    while running:
        clock.tick(144)                                         # to limit to 144 loops/sec
        screen.fill((0,0,0))                            #bckg screen painted black and remove the old images of the player
        screen.blit(esc,(20,20))            #backlight the image of the font's text with the starting pt of the image(20,20 in top left corner)            
        for event in pg.event.get():
            if event.type== pg.QUIT:
                running=False                   #to stop the running when X icon is clicked and Quit even is flagged
            if event.type==pg.KEYDOWN:     #to check for any key press and deal according to used key
                if event.key==pg.K_ESCAPE:
                    running = False
                elif event.key==pg.K_r and won:
                    won=False
                    revealed=False
                    player.__init__(maze.start)
                elif event.key==pg.K_i and not won:
                    revealed=True
                elif not won:
                    player.handle_key(event.key,maze)
        if not won:       
            display_grid(maze,screen,player,revealed,revfont)
        win,msg=player.victory(maze,revealed)
        if win:
            draw_victory_screen(screen,msg,esc,retry,vfont)
            won=True
        pg.display.flip()
    pg.quit()

#funtion calling and large organiser
def main():
    while True:
        try:
            f_loc= input('Enter the location of the .txt file that contains the map: ').strip()
            maze=map_reader(f_loc)           
            maze.s_path=BFS(maze)        #maze.s_path has actual path
            if maze.s_path==None:
                print('There is no valid path to the Goal from the Start.')
            else:
                break
        except FileNotFoundError:
            print('Please enter a valid .txt file existing in the same folder as the progamme to continue.')
        except ValueError as ve:
            print(ve)
    window_run(maze)
#endregion

if __name__=='__main__':
    main()
