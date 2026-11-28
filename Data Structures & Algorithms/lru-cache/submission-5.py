class Node:
    def __init__(self, prev, next, key=None):
        self.prev = prev
        self.next = next
        self.key = key

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.length = 0

        # key: (node, val)
        self.keyNodeValMap = {}

        dummyHead = Node(None, None)
        dummyTail = Node(dummyHead, None)
        dummyHead.next = dummyTail

        self.dummyHead = dummyHead
        self.dummyTail = dummyTail

    def __promote(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

        self.dummyTail.prev.next = node

        dummyTailPrev = self.dummyTail.prev

        self.dummyTail.prev = node
        node.prev = dummyTailPrev
        node.next = self.dummyTail

    def get(self, key: int) -> int:
        if key in self.keyNodeValMap:
            # promote the node to the back (tail)
            node = self.keyNodeValMap[key][0]
            self.__promote(node=node)

            return self.keyNodeValMap[key][1]
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.keyNodeValMap:
            node = self.keyNodeValMap[key][0]
            self.keyNodeValMap[key] = (node, value)
            self.__promote(self.keyNodeValMap[key][0])
            return

        if self.length == self.capacity:
            # evict node to the right of dummyHead (evict head)
            node = self.dummyHead.next
            self.dummyHead.next = node.next
            node.next.prev = self.dummyHead

            del self.keyNodeValMap[node.key]

            # decrement length
            self.length -= 1
        
        # add to node to tail
        node = Node(self.dummyTail.prev, self.dummyTail, key)
        self.dummyTail.prev.next = node
        self.dummyTail.prev = node

        # add key to map
        self.keyNodeValMap[key] = (node, value)

        # increment length
        self.length += 1

