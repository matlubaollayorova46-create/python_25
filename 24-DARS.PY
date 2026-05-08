class TreeNode:
  def __init__(self, data):
    self.data = data
    self.left = None
    self.right = None

root = TreeNode('R')
nodeA = TreeNode('A')
nodeB = TreeNode('B')
nodeC = TreeNode('C')
nodeD = TreeNode('D')
nodeE = TreeNode('E')
nodeF = TreeNode('F')
nodeG = TreeNode('G')

root.left = nodeA
root.right = nodeB

nodeA.left = nodeC
nodeA.right = nodeD

nodeB.left = nodeE
nodeB.right = nodeF

nodeF.left = nodeG

# Test
print("root.right.left.data:", root.right.left.data)
chop etish ( "Salom, Dunyo!" )

x  =  "Python" 
y  =  "is" 
z  =  "ajoyib" 
print ( x , y , z )


age = 36
txt = f"My name is John, I am {age}"
print(txt)
txt = f"The price is {20 * 59} dollars"
print(txt)