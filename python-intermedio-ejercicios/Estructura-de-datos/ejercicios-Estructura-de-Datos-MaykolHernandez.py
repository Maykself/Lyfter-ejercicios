class Node:

    def __init__(self, data, next_node = None):
        self.data = data
        self.next_node = next_node


class Queue:

    def __init__(self):
        self.head = None
        self.back = None

    def enqueue(self, Node = None):
        if self.head == None and self.back == None:
            self.head = Node
            self.back = Node
        else:
            self.back.next_node = Node
            self.back = Node

    def dequeue(self):
        
        # empty queue
        if self.head == None:
            raise ValueError("Empty queue")

        removed_node = self.head

        # 1 element only
        if self.head == self.back:
            removed_node = self.head
            self.back = None
            self.head = None
            return removed_node
        else:# regular dequeue process
            self.head = self.head.next_node

        return removed_node

    def display_nodes(self):
        runner = self.head
        if runner != None:
            while runner.next_node != None:
                print(f"{runner.data} \n")
                runner = runner.next_node
        if runner == self.back:
            print(f"{runner.data} \n")

node1 = Node("Hola soy nodo 1")
node2 = Node("Hola soy nodo 2")
node3 = Node("Hola soy nodo 3")

queue1 = Queue()

queue1.enqueue(node1)
queue1.enqueue(node2)
queue1.enqueue(node3)

queue1.display_nodes()

queue1.dequeue()

queue1.display_nodes()



