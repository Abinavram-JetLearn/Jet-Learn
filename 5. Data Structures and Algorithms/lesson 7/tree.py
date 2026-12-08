class Node():
    def __init__(self, value, ):
        self.value = value
        self.left = None
        self.right = None

root = Node(7)
root.left = Node(1)
root.right = Node(5)
root.left.left = Node(3)
root.left.right = Node(6)
root.right.left = Node(2)
root.right.right = Node(0)
root.left.left.left = Node(4)
root.right.right.right = Node(8)
# inorder - L -> Root -> R 432672508
# preorder - Root -> L -> R 
# postorder - L -> R -> Root