# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def reverseOddLevels(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        self.bfs(root)
        return root
    

    def bfs(self, root):
        q = deque()
        q.append(root)
        run = 1
        depth = -1

        while len(q) > 0:
            
            count = 0 
            depth += 1

            if depth % 2 == 0:
                while run > 0:
                    
                    temp = q.popleft()
                    run -= 1

                    if temp.left:
                        q.append(temp.left)
                        count += 1
                    
                    if temp.right:
                        q.append(temp.right)
                        count += 1
                    
            
            else:
                address = []
                value = []
                while run > 0:
                    
                    temp = q.popleft()
                    run -= 1
                    address.append(temp)
                    value.append(temp.val)

                    if temp.left:
                        q.append(temp.left)
                        count += 1
                    
                    if temp.right:
                        q.append(temp.right)
                        count += 1
                
                j = len(address)-1
                i = 0
                while j >= 0:
                    address[i].val = value[j] 
                    i += 1
                    j -= 1
            
            run = count
                




















