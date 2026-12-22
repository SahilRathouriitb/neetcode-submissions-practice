class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        initial = '0000'
        q = deque()
        tracker = set()
        deadends = set(deadends)

        if initial in deadends:
            return -1

        q.append('0000')
        tracker.add('0000')

        depth = self.bfs(q, tracker, deadends, target)
        return depth

    def bfs(self, q, tracker, deadends, target):
        level_counter = 1
        temp_item = 1

        while len(q) > 0:

            item_count = temp_item
            temp_item = 0

            while item_count > 0:

                temp = q.popleft()
                temp = list(temp)
                

                for i in range(len(temp)):
                    b = temp.copy()
                    b[i] = str((int(b[i]) + 1) % 10)
                    s1 = ''.join(b)

                    if s1 == target:
                        return level_counter

                    if s1 not in tracker and s1 not in deadends:
                        tracker.add(s1)
                        q.append(s1)
                        temp_item += 1

                    c = temp.copy()
                    c[i] = str((int(c[i])-1) % 10)
                    s2 = ''.join(c)

                    if s2 == target:
                        return level_counter
                    
                    if s2 not in tracker and s2 not in deadends:
                        tracker.add(s2)
                        q.append(s2)
                        temp_item += 1
                        
                item_count -= 1

            level_counter += 1
            
            
        return -1 

                

        