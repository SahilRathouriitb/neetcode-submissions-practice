class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        return self.bfs_outer(grid)


    def bfs_outer(self, grid):
        total_v = 0
        tracker = set()
        q = deque()

        for i in range(len(grid)):
            for j in range(len(grid[i])):

                if grid[i][j] == 0:
                    continue

                total_v += 1

                if grid[i][j] == 2:
                    q.append((i,j))
                    tracker.add((i,j))
        mins = self.bfs_inner(tracker, grid, q)
        #print(tracker, total_v, mins)
        if len(tracker) == total_v:
            return mins
        else:
            return -1

    def bfs_inner(self, tracker, grid, q):
        count = len(q)
        mins = -1
        while True:

            temp = 0
            while count > 0:

                ind = q.popleft()
                count -= 1

                if (ind[1] - 1 >= 0) and (grid[ind[0]][ind[1]-1] != 0) and ((ind[0], ind[1]-1) not in tracker):
                    temp += 1
                    q.append((ind[0], ind[1]-1))
                    tracker.add((ind[0], ind[1]-1))


                if (ind[1] + 1 < len(grid[0])) and (grid[ind[0]][ind[1]+1] != 0) and ((ind[0], ind[1]+1) not in tracker):
                    temp += 1
                    q.append((ind[0], ind[1]+1))
                    tracker.add((ind[0], ind[1]+1))

                if (ind[0]-1 >= 0) and (grid[ind[0]-1][ind[1]] != 0) and ((ind[0]-1, ind[1]) not in tracker):
                    temp += 1
                    q.append((ind[0]-1, ind[1]))
                    tracker.add((ind[0]-1, ind[1]))

                if (ind[0] + 1 < len(grid)) and (grid[ind[0]+1][ind[1]] != 0) and ((ind[0]+1, ind[1]) not in tracker):
                    temp += 1
                    q.append((ind[0]+1, ind[1]))
                    tracker.add((ind[0]+1, ind[1]))

            mins += 1
            count = temp
            if temp == 0:
                break


        return mins