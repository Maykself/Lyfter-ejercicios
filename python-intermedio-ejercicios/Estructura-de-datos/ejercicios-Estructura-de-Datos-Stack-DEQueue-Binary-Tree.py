
class Node:

    def __init__(self, data, next_node = None):
        self.data = data
        self.next_node = next_node

class BinaryTreeNode:

    def __init__(self, data, left_node = None, right_node = None):
        self.data = data
        self.left_node = left_node
        self.right_node = right_node

class Stack:

    def __init__(self, top_node = None):
        self.top_node = top_node

    def push(self,new_node):
        if not self.top_node:
            self.top_node = new_node
        else:
            new_node.next_node = self.top_node
            self.top_node = new_node

    def pop(self):
        if not self.top_node.next_node:
            self.top_node = None

        self.top_node = self.top_node.next_node

    def display_nodes(self):
        if not self.top_node.next_node:
            print(F" {self.top_node.data} \n")

        runner = self.top_node
        while runner != None:
            print(f"{runner.data} \n")
            runner = runner.next_node

class DoubleEndedQueue:
    def __init__(self, new_node = None):
        self.head = new_node
        self.back = new_node

    def push_left(self, new_node):
        if self.head == None and self.back == None:
            self.head = new_node
            self.back = new_node
        else:
            new_node.next_node = self.head
            self.head = new_node

    def push_right(self, new_node):
        if self.head == None and self.back == None:
            self.head = new_node
            self.back = new_node
        else:
            self.back.next_node = new_node
            self.back = new_node

    def pop_left(self):
        if self.head == None and self.back == None:
            return None
        else:
            self.head = self.head.next_node
            return self.head

    def pop_right(self):
        if self.head == None and self.back == None:
            return None
        
        if self.head == self.back:
            self.head = None
            self.back = None
            
        runner = self.head
        while runner.next_node != self.back:
            runner = runner.next_node
        
        runner.next_node = None
        self.back = runner

    def display_nodes(self):
        if not self.head.next_node:
            print(F" {self.head.data} \n")
        else:
            runner = self.head
            while runner != None:
                print(f"{runner.data} \n")
                runner = runner.next_node

class BinaryTree:

    def __init__(self, root_node = None):
        self.root_node = root_node

    def display_nodes(self, runner):
        if runner is None:
            return

        print(runner.data)
        self.display_nodes(runner.left_node)

        self.display_nodes(runner.right_node)

#-----------------------------------------------------------------------------
#Prueba de el BinaryTree

BT_node1 = BinaryTreeNode("Hola soy nodo 1")
BT_node2 = BinaryTreeNode("Hola soy nodo 2")
BT_node3 = BinaryTreeNode("Hola soy nodo 3")
BT_node4 = BinaryTreeNode("Hola soy nodo 4")

binary_tree_1 = BinaryTree(BT_node1)
binary_tree_1.root_node.left_node = BT_node2
binary_tree_1.root_node.right_node = BT_node3
binary_tree_1.root_node.left_node.left_node = BT_node4

binary_tree_1.display_nodes(binary_tree_1.root_node)

#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
#Prueba de el DoubleEndedQueue

# node1 = Node("Hola soy nodo 1")
# node2 = Node("Hola soy nodo 2")
# node3 = Node("Hola soy nodo 3")

# dequeue_1 = DoubleEndedQueue()
# dequeue_1.push_left(node1)
# dequeue_1.push_right(node2)
# dequeue_1.push_right(node3)

# dequeue_1.display_nodes()

# dequeue_1.pop_left()
# dequeue_1.pop_right()

# print("Despues de hacer pop_right()")

# dequeue_1.display_nodes()

#-----------------------------------------------------------------------------

#Prueba de el Stack

#node1 = Node("Hola soy nodo 1")
#node2 = Node("Hola soy nodo 2")
#node3 = Node("Hola soy nodo 3")

#stack_1 = Stack()
#stack_1.push(node1)
#stack_1.push(node2)
#stack_1.push(node3)

#stack_1.display_nodes()

#stack_1.pop()

#stack_1.display_nodes()

#-----------------------------------------------------------------------------

