class Solution:

    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        q_p = deque()
        q_a = deque()
        tracker_p = set()
        tracker_a = set()

        for i in range(len(heights)):
            q_p.append((i,0))
            tracker_p.add((i,0))

            q_a.append((i,len(heights[0])-1))
            tracker_a.add((i,len(heights[0])-1))

        for j in range(0,len(heights[0])):

            if (0,j) not in tracker_p:
                q_p.append((0,j))
                tracker_p.add((0,j))

            if (len(heights)-1,j) not in tracker_a:
                q_a.append((len(heights)-1,j))
                tracker_a.add((len(heights)-1,j))

        #print(tracker_a)
        #print(tracker_p)

        self.bfs(tracker_p, q_p, heights)
        self.bfs(tracker_a, q_a, heights)

        output = []
        for i in range(len(heights)):
            for j in range(len(heights[0])):

                if (i,j) in tracker_p and (i,j) in tracker_a:
                    output.append([i,j])

        return output

    def bfs(self, tracker, q, grid):

        while len(q) > 0:
            temp = q.popleft()
            #print(temp)
            val = grid[temp[0]][temp[1]]

            if temp[0]-1>= 0 and (temp[0]-1, temp[1]) not in tracker and grid[temp[0]-1][temp[1]] >= val:
                tracker.add((temp[0]-1, temp[1]))
                q.append((temp[0]-1, temp[1]))
            
            if temp[0]+1 < len(grid) and (temp[0]+1, temp[1]) not in tracker and grid[temp[0]+1][temp[1]] >= val:
                tracker.add((temp[0]+1, temp[1]))
                q.append((temp[0]+1, temp[1]))

            if temp[1]-1 >= 0 and (temp[0], temp[1]-1) not in tracker and grid[temp[0]][temp[1]-1] >= val:
                tracker.add((temp[0], temp[1]-1))
                q.append((temp[0], temp[1]-1))

            if temp[1]+1 < len(grid[0]) and (temp[0], temp[1]+1) not in tracker and grid[temp[0]][temp[1]+1] >= val:
                tracker.add((temp[0], temp[1]+1))
                q.append((temp[0], temp[1]+1))
