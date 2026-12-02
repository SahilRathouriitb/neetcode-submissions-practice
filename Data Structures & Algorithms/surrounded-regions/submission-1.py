class Solution:

    def solve(self, board: List[List[str]]) -> None:
        master_tracker = set()

        for i in range(len(board)):
            for j in range(len(board[0])):

                if board[i][j] == "O":
                    tracker = set()
                    q = deque()
                    tracker.add((i,j))
                    q.append((i,j))
                    val = self.bfs(board, tracker, q, master_tracker)

                    if val:
                        for k in tracker:
                            board[k[0]][k[1]] = 'X'
                        continue

                    master_tracker = master_tracker.union(tracker)

    def bfs(self,grid, tracker, q, master_tracker):
        check = 0
        while len(q) > 0:

            temp = q.popleft()
            if temp in master_tracker:
                   return False
            val = "O"
            if temp[0] in {0, len(grid)-1} or temp[1] in {0, len(grid[0])-1}:
                check = 1


            if temp[0]-1>= 0 and (temp[0]-1, temp[1]) not in tracker and grid[temp[0]-1][temp[1]] == val:
                            tracker.add((temp[0]-1, temp[1]))
                            q.append((temp[0]-1, temp[1]))   
                        
            if temp[0]+1 < len(grid) and (temp[0]+1, temp[1]) not in tracker and grid[temp[0]+1][temp[1]] == val:
                            tracker.add((temp[0]+1, temp[1]))
                            q.append((temp[0]+1, temp[1]))
            
            if temp[1]-1 >= 0 and (temp[0], temp[1]-1) not in tracker and grid[temp[0]][temp[1]-1] == val:
                            tracker.add((temp[0], temp[1]-1))
                            q.append((temp[0], temp[1]-1))
            
            if temp[1]+1 < len(grid[0]) and (temp[0], temp[1]+1) not in tracker and grid[temp[0]][temp[1]+1] == val:
                            tracker.add((temp[0], temp[1]+1))
                            q.append((temp[0], temp[1]+1))
            
        if check == 0:
                return True
        return False                
                    

        