How it works:

* Generation: The maze maker uses a method called Stack-based Depth-First Search. It acts like a mouse that moves through the grid. The mouse randomly breaks walls to create a maze where every cell is connected by a path.

The maze maker uses a grid to create the maze.

* Data Structure: The maze is drawn using two arrays: northWall and eastWall. These arrays help show which walls are present, in the maze.

* Solver: The solver uses a backtracking algorithm to find the path.

The current path is shown with a Red Dot.

Blue Dots mark the paths that the mouse has tried but did not work out.
