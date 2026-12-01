class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        q = deque()
        tracker = set()
        node = (sr, sc)
        self.bfs_inner(tracker, q, image, node, color)
        return image

    def bfs_inner(self, tracker, q, image, node, color):
        q.append(node)
        tracker.add(node)
        match = image[node[0]][node[1]]
        image[node[0]][node[1]] = color

        while len(q) > 0:

            temp = q.popleft()

            if temp[0]-1 >= 0 and (temp[0]-1,temp[1]) not in tracker and image[temp[0]-1][temp[1]] == match:
                q.append((temp[0]-1, temp[1]))
                tracker.add((temp[0]-1, temp[1]))
                image[temp[0]-1][temp[1]] = color

            if temp[0]+1 < len(image) and (temp[0]+1,temp[1]) not in tracker and image[temp[0]+1][temp[1]] == match:
                q.append((temp[0]+1, temp[1]))
                tracker.add((temp[0]+1, temp[1]))
                image[temp[0]+1][temp[1]] = color
            
            if temp[1]-1 >= 0 and  (temp[0],temp[1]-1) not in tracker and image[temp[0]][temp[1]-1] == match:
                q.append((temp[0], temp[1]-1))
                tracker.add((temp[0], temp[1]-1))
                image[temp[0]][temp[1]-1] = color

            if temp[1]+1 < len(image[0]) and  (temp[0],temp[1]+1) not in tracker and  image[temp[0]][temp[1]+1] == match:
                q.append((temp[0], temp[1]+1))
                tracker.add((temp[0], temp[1]+1))
                image[temp[0]][temp[1]+1] = color
             




            


