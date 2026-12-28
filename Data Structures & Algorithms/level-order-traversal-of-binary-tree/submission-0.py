# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # return list of lists where the ith index contains the nodes for that level
        result = []

        q = deque() 
        q.append(root)
        while len(q) > 0:
            level = []
            for i in range(len(q)):
                curr = q.popleft()
                if curr == None:
                    continue
                level.append(curr.val)
                q.append(curr.left)
                q.append(curr.right)
            if len(level) > 0:
                result.append(level)

        return result

        