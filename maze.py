import pygame
import random
import time

# --- CONFIGURATION ---
R, C = 15, 20  # Rows and Columns
CELL_SIZE = 40
OFFSET = 50 # Margin for the screen
WIDTH, HEIGHT = C * CELL_SIZE + OFFSET * 2, R * CELL_SIZE + OFFSET * 2

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (255, 0, 0)   # Solver path
BLUE  = (0, 0, 255)  # Backtracked/Dead end
GREEN = (0, 255, 0)  # Start/End points

# --- DATA STRUCTURES (From Assignment) ---
# 1 = Wall intact, 0 = Wall removed
northWall = [[1 for _ in range(C)] for _ in range(R)]
eastWall = [[1 for _ in range(C)] for _ in range(R)]
visited = [[False for _ in range(C)] for _ in range(R)]

# Phantom row/column for boundaries
bottomEdge = [1 for _ in range(C)] 
leftEdge = [1 for _ in range(R)]

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Generator and Solver")

def draw_maze(current_pos=None, path=[], dead_ends=set()):
    screen.fill(WHITE)
    
    for r in range(R):
        for c in range(C):
            x = OFFSET + c * CELL_SIZE
            y = OFFSET + r * CELL_SIZE
            
            # Draw North Wall
            if northWall[r][c] == 1:
                pygame.draw.line(screen, BLACK, (x, y), (x + CELL_SIZE, y), 2)
            # Draw East Wall
            if eastWall[r][c] == 1:
                pygame.draw.line(screen, BLACK, (x + CELL_SIZE, y), (x + CELL_SIZE, y + CELL_SIZE), 2)
            
            # Drawing the Left Edge (Phantom Logic)
            if c == 0 and leftEdge[r] == 1:
                pygame.draw.line(screen, BLACK, (x, y), (x, y + CELL_SIZE), 2)
            # Drawing the Bottom Edge (Phantom Logic)
            if r == R - 1 and bottomEdge[c] == 1:
                pygame.draw.line(screen, BLACK, (x, y + CELL_SIZE), (x + CELL_SIZE, y + CELL_SIZE), 2)

            # Draw Solver Dots
            if (r, c) in dead_ends:
                pygame.draw.circle(screen, BLUE, (x + CELL_SIZE//2, y + CELL_SIZE//2), CELL_SIZE//4)
            elif (r, c) in path:
                pygame.draw.circle(screen, RED, (x + CELL_SIZE//2, y + CELL_SIZE//2), CELL_SIZE//4)

def generate():
    stack = [(0, 0)]
    visited[0][0] = True
    
    while stack:
        r, c = stack[-1]
        neighbors = []
        
        # Directions: (dr, dc, wall_type, neighbor_coords)
        for dr, dc, wall in [(-1, 0, 'N'), (1, 0, 'S'), (0, 1, 'E'), (0, -1, 'W')]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and not visited[nr][nc]:
                neighbors.append((nr, nc, wall))
        
        if neighbors:
            nr, nc, wall = random.choice(neighbors)
            if wall == 'N': northWall[r][c] = 0
            elif wall == 'S': northWall[nr][nc] = 0
            elif wall == 'E': eastWall[r][c] = 0
            elif wall == 'W': eastWall[nr][nc] = 0 # Breaking neighbor's east wall
            
            visited[nr][nc] = True
            stack.append((nr, nc))
            
            # Animation Step
            draw_maze()
            pygame.display.flip()
            time.sleep(0.02)
        else:
            stack.pop()

def solve():
    # Start left edge, end right edge
    start, end = (0, 0), (R-1, C-1)
    stack = [start]
    solve_visited = {start}
    dead_ends = set()

    while stack:
        r, c = stack[-1]
        if (r, c) == end: break
        
        # Check moves (only where walls are 0)
        found_move = False
        moves = [(-1, 0, 'N'), (1, 0, 'S'), (0, 1, 'E'), (0, -1, 'W')]
        random.shuffle(moves)

        for dr, dc, wall in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and (nr, nc) not in solve_visited:
                can_move = False
                if wall == 'N' and northWall[r][c] == 0: can_move = True
                elif wall == 'S' and northWall[nr][nc] == 0: can_move = True
                elif wall == 'E' and eastWall[r][c] == 0: can_move = True
                elif wall == 'W' and eastWall[nr][nc] == 0: can_move = True
                
                if can_move:
                    solve_visited.add((nr, nc))
                    stack.append((nr, nc))
                    found_move = True
                    break
        
        if not found_move:
            dead_ends.add(stack.pop())
            
        draw_maze(path=stack, dead_ends=dead_ends)
        pygame.display.flip()
        time.sleep(0.05)

# Run logic
generate()
# Open entrance/exit
leftEdge[0] = 0
eastWall[R-1][C-1] = 0
solve()

# Keep window open
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False
pygame.quit()