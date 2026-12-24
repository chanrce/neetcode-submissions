# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        #create result list
        res=[]
        #create queue
        q=collections.deque()
        #append root to queue
        q.append(root)
        #while there is a q:
        while q:
            #track length of q
            qLen=len(q)
            level=[]
            #for the # of nodes in level:
            for i in range(qLen):
                #pop from queue and make node= to that
                node=q.popleft()
                #if non empty node
                if node:
                    # add that node to the level
                    level.append(node.val)
                    # append left and right children to the q
                    q.append(node.left)
                    q.append(node.right)
            # if level, append level to result    
            if level:
                res.append(level)
        #return result
        return res
