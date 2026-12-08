
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        ans=0
        allpaths=[]
        def dfs(node,curr_path):
            nonlocal allpaths
            if not node:
                return
            curr_path.append(node.val)
            if not node.left and not node.right:
                allpaths.append(curr_path)
            else:
                dfs(node.left,curr_path)
                dfs(node.right,curr_path)
            curr_path.pop()
        dfs(root,[])
        num=""
        for path in allpaths:
            for i in range(len(path)):
                num+=str(path[i])
            ans+=int(num)
            num=""
        return ans
