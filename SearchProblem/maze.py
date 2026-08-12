import heapq

def manhattan_distance(state,goal):
        row, col = state
        if goal is None:
            raise Exception("Goal is not set")
        r_goal, c_goal = goal
        return abs(r_goal - row) + abs(c_goal - col)

class Node():
    def __init__(self, state, parent, action, cost):
        self.state = state
        self.parent = parent
        self.action = action
        self.cost = cost

# Depth First Search
class StackFrontier():
    def __init__(self):
        self.frontier = []

    def add(self, node):
        self.frontier.append(node)

    def contains_state(self, state):
        return any(node.state == state for node in self.frontier)

    def empty(self):
        return len(self.frontier) == 0
    
    def remove(self):
        if self.empty():
            raise Exception("Empty frontier")
        return self.frontier.pop()

    def remove_state(self, state):
        for i, node in enumerate(self.frontier):
            if node.state == state:
                return self.frontier.pop(i)
        raise Exception("Node not found in frontier")

# Breadth First Search
class QueueFrontier(StackFrontier):

    def remove(self):
        if self.empty():
            raise Exception("Empty frontier")
        return self.frontier.pop(0)

# Priority Queue Frontier
class PriorityQueueFrontier(StackFrontier):
    def __init__(self):
        self.frontier = []
        self.counter = 0

    def empty(self):
        return len(self.frontier) == 0

    def add(self,node, priority):
        heapq.heappush(self.frontier, (priority, self.counter, node))
        self.counter += 1

    def remove(self):
        if self.empty():
            raise Exception("Empty frontier")
        return heapq.heappop(self.frontier)[2]

    def remove_state(self, state):
        for i, (_,_, node) in enumerate(self.frontier):
            if node.state == state:
                return heapq.heappop(self.frontier)[2]
        raise Exception("Node not found in frontier")

    def contains_state(self, state):
        return any(node.state == state for _, _, node in self.frontier)

#Greedy Best First Search Frontier
class GreedyBestFirstFrontier(PriorityQueueFrontier):
    def __init__(self,goal):
        super().__init__()
        self.goal = goal
        

    def add(self, node):
        priority = manhattan_distance(node.state, self.goal)
        super().add(node, priority)

class AStarFrontier(GreedyBestFirstFrontier):
    def __init__(self,goal):
        super().__init__(goal)
    
    def add(self,node):
        priority = manhattan_distance(node.state, self.goal) + node.cost
        PriorityQueueFrontier.add(self,node, priority)
    
class Maze():

    def __init__(self,filename):
        with open(filename) as f:
            #f.read() reads the entire file as a single string
            #splitlines() splits the string into a list of lines
            contents = f.read().splitlines()

            self.height = len(contents)
            self.width = max(len(line) for line in contents)

            self.start = None
            self.goal = None
            self.walls = []
            for i in range(self.height):
                row = []
                for j in range(self.width):
                    try:
                        char = contents[i][j]
                    except IndexError:
                        char = ' '
                    
                    if char == "#":
                        row.append(True)
                    else:
                        row.append(False)
                        if char == "A":
                            if self.start is not None:
                                raise Exception("Multiple start states")
                            self.start = (i,j)
                        elif char == "B":
                            if self.goal is not None:
                                raise Exception("Multiple goal states")
                            self.goal = (i,j)
                self.walls.append(row)

            if self.start is None:
                raise Exception("maze must have exactly one start point")
            if self.goal is None:
                raise Exception("maze must have exactly one goal")

            self.solution = None
                    

    def neighbors(self,state):
        row,col = state
        candidates = [
            (row-1,col, "up"), 
            (row+1,col, "down"),
            (row,col-1, "left"),
            (row,col+1, "right")
        ]

        result = []
        for i, (r,c,a) in enumerate(candidates):
            if 0 <= r < self.height and 0 <= c < self.width:
                if not self.walls[r][c]:
                    result.append(candidates[i])
        return result

    def manhattan_distance(self, state):
        return manhattan_distance(state, self.goal)

    def print(self):
        solution = self.solution if self.solution is not None else []

        for i in range(self.height):
            for j in range(self.width):
                if self.walls[i][j]:
                    print("\033[34m█\033[0m", end="")
                elif(i,j) == self.start:
                    print("A", end="")
                elif(i,j) == self.goal:
                    print("B", end="")
                elif(i,j) in solution:
                    print("*", end="")
                else: 
                    print(" ", end="")
            print()

    def solve(self):
        #finding soltuion to maze if it exists
        self.num_explored = 0

        #initilaize frontier to just the starting position
        start = Node(self.start, None, None, 0)
        frontier = QueueFrontier()
        frontier.add(start)

        #Initialize an empty explored set
        self.explored = set()

        while True:
            if frontier.empty():
                raise Exception("No solution")
            
            node = frontier.remove()
            self.num_explored += 1
            #check if we have reached the goal
            if node.state == self.goal:
                # actions = []
                cells = [] #for appending states to goal path

                while node.parent is not None:
                    # actions.append(node.action)
                    cells.append(node.state)
                    node = node.parent
                # actions.reverse()
                cells.reverse()

                # self.solution = (actions, cells)
                self.solution = cells
                return
            
            #if not then keep exploring
            self.explored.add(node.state)

            for (r,c,action) in self.neighbors(node.state):
                if  not frontier.contains_state((r,c)) and  (r,c)not in self.explored:
                    child = Node(state= (r,c), parent = node, action = action, cost = node.cost + 1)
                    frontier.add(child)


    def solve_greedy(self):
        #finding soltuion to maze if it exists
        self.num_explored = 0

        #initilaize frontier to just the starting position
        start = Node(self.start, None, None,0)
        frontier = GreedyBestFirstFrontier(self.goal)
        frontier.add(start)

        #Initialize an empty explored set
        self.explored = set()

        while True:
            if frontier.empty():
                raise Exception("No solution")
            
            node = frontier.remove()
            self.num_explored += 1
            #check if we have reached the goal
            if node.state == self.goal:
                # actions = []
                cells = [] #for appending states to goal path

                while node.parent is not None:
                    # actions.append(node.action)
                    cells.append(node.state)
                    node = node.parent
                # actions.reverse()
                cells.reverse()

                # self.solution = (actions, cells)
                self.solution = cells
                return
            
            #if not then keep exploring
            self.explored.add(node.state)

            for (r,c,action) in self.neighbors(node.state):
                if  not frontier.contains_state((r,c)) and  (r,c)not in self.explored:
                    child = Node(state= (r,c), parent = node, action = action, cost = node.cost + 1)
                    frontier.add(child)

    def solve_a_star(self):
        #finding soltuion to maze if it exists
        self.num_explored = 0

        #initilaize frontier to just the starting position
        start = Node(self.start, None, None, 0)
        frontier = AStarFrontier(self.goal)
        frontier.add(start)

        #Initialize an empty explored set
        self.explored = set()

        while True:
            if frontier.empty():
                raise Exception("No solution")
            
            node = frontier.remove()
            self.num_explored += 1
            #check if we have reached the goal
            if node.state == self.goal:
                # actions = []
                cells = [] #for appending states to goal path

                while node.parent is not None:
                    # actions.append(node.action)
                    cells.append(node.state)
                    node = node.parent
                # actions.reverse()
                cells.reverse()

                # self.solution = (actions, cells)
                self.solution = cells
                return
            
            #if not then keep exploring
            self.explored.add(node.state)

            for (r,c,action) in self.neighbors(node.state):
                if  not frontier.contains_state((r,c)) and  (r,c)not in self.explored:
                    child = Node(state= (r,c), parent = node, action = action, cost = node.cost + 1)
                    frontier.add(child)

if __name__ == "__main__":
    import sys
    from pathlib import Path

    for fn in ['solve', 'solve_greedy', 'solve_a_star']:
        m = Maze('maze5.txt')
        getattr(m, fn)()
        print(fn, 'explored=', m.num_explored, 'path=', len(m.solution))
        m.print()
        print()

    # maze_file = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("maze.txt")

    # m = Maze(str(maze_file))

    # print("Initial maze:")
    # m.print()
    # print()

    # m.solve_a_star()

    # print("Solved maze:")
    # m.print()
    # print()
    # print(f"States explored: {m.num_explored}")