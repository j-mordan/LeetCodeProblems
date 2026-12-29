# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """
        if root == None:
            return 'x '
        else:
            return str(root.val) + ' ' + self.serialize(root.left) + self.serialize(root.right)
        

    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """
        tokens = iter(data.split(' '))
        def build():
            val = next(tokens)
            if val == 'x':
                return None
            node = TreeNode(int(val))
            node.left = build()
            node.right = build()
            return node

        return build()

#notes: Learn DFSs, iter, next. Learn to recognize when DFS works, and when to use helper function recursion instead of a dummy node.
#mastery of concepts: 6/10. Serialize was easy, deserialize is easy when I see it, but it was hard to come up with.