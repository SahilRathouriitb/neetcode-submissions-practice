class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        # Now we need to apply the dfs and modify the grid in place, dfs will be applied on the graph
        self.bfs_outer(grid)
        #return grid
        

    def bfs_outer(self, grid):

        for i in range(len(grid)):            
            for j in range(len(grid[i])):

                if grid[i][j] == 0:
                    self.bfs_inner(grid, (i,j))
        

    def bfs_inner(self, grid, index):

        tracker = set()
        depth = 0
        q = deque()
        q.append(index)
        tracker.add(index)

        count = 1

        while True:
            temp = 0

            while count > 0:

                count -= 1
                ind = q.popleft()

                if grid[ind[0]][ind[1]] <= depth and depth != 0:
                    continue


                if grid[ind[0]][ind[1]] > depth:
                    grid[ind[0]][ind[1]] = depth

                if ind[1] - 1 >= 0 and grid[ind[0]][ind[1]-1] not in [-1, 0] and (ind[0], ind[1]-1) not in tracker:
                    temp += 1
                    q.append((ind[0], ind[1]-1))
                    tracker.add((ind[0], ind[1]-1))

                if ind[1] + 1 < len(grid[0]) and grid[ind[0]][ind[1]+1] not in [-1, 0] and (ind[0], ind[1]+1) not in tracker:
                    temp += 1
                    q.append((ind[0], ind[1]+1))
                    tracker.add((ind[0], ind[1]+1))
                            
                if ind[0]-1 >= 0 and grid[ind[0]-1][ind[1]] not in [-1, 0] and (ind[0]-1, ind[1]) not in tracker :
                    temp += 1
                    q.append((ind[0]-1, ind[1]))
                    tracker.add((ind[0]-1, ind[1]))

                if ind[0] + 1 < len(grid) and grid[ind[0]+1][ind[1]] not in [-1, 0] and (ind[0]+1, ind[1]) not in tracker:
                    temp += 1
                    q.append((ind[0]+1, ind[1]))
                    tracker.add((ind[0]+1, ind[1]))

            depth += 1
            count = temp 
            if len(q) == 0:
                break

