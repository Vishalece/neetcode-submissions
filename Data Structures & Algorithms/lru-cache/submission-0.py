class Node:
    def __init__(self,key : int, val : int):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        self.left = Node(0,0)
        self.right = Node(0,0)
        self.left.next = self.right
        self.right.prev = self.left
    
    def remove(self, node : Node):
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def insert(self,node):
        node.prev = self.right.prev
        self.right.prev.next = node
        node.next = self.right
        self.right.prev = node


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:               
            node = self.cache[key]
            self.remove(node)
            node.val = value
        else:
            self.cache[key] = Node(key,value)
            
        self.insert(self.cache[key])
        if(len(self.cache)) > self.cap:
            rm = self.left.next.key
            self.remove(self.left.next)
            del self.cache[rm]
        
        
            

        

        
