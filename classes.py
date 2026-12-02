class Grid:
    grid = []
    maxY = 0
    maxX = 0

    def __init__(self, grid):
        self.grid = grid
        self.maxY = len(grid)
        self.maxX = len(grid[0])

    def getDirectNeighbors(self, x: int, y: int) -> list[str]:
        neighbors = []
        if(y > 0): #check upper neighbors
            neighbors.append(self.grid[y-1][x]) #upper
        if(x > 0): #left
            neighbors.append(self.grid[y][x-1])
        if(x < self.maxX - 1): #right
            neighbors.append(self.grid[y][x+1])
        if(y < self.maxY - 1):
            neighbors.append(self.grid[y+1][x]) #lower
        return neighbors
    
    def getAllNeighbors(self, x: int, y: int) -> list[str]:
        neighbors = []
        if(y > 0): #check upper neighbors
            if(x > 0): #upper left
                neighbors.append(self.grid[y-1][x-1])
            neighbors.append(self.grid[y-1][x]) #upper middle
            if(x < self.maxX - 1): #upper right
                neighbors.append(self.grid[y-1][x+1])
        if(x > 0): #left
            neighbors.append(self.grid[y][x-1])
        if(x < self.maxX - 1): #right
            neighbors.append(self.grid[y][x+1])
        if(y < self.maxY - 1):
            if(x > 0): #lower left
                neighbors.append(self.grid[y+1][x-1])
            neighbors.append(self.grid[y+1][x]) #lower middle
            if(x < self.maxX - 1): #lower right
                neighbors.append(self.grid[y+1][x+1])
        return neighbors

