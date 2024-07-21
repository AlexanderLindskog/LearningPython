import copy


class MyLinkedList:

    def __init__(self, val=None):
        self.val = val
        self.next = None

    def get(self, index: int) -> int:
        node = self
        for i in range(index):
            if node.next is None:
                return -1
            node = node.next
        return node.val

    def add_at_head(self, val: int) -> None:
        if self.val is not None:
            node = copy.deepcopy(self)
            self.next = node
            self.val = val
        else:
            self.val = val

    def add_at_tail(self, val: int) -> None:
        if self.val is None:
            self.val = val
        else:
            node = self
            while node.next is not None:
                node = node.next
            else:
                node.next = MyLinkedList(val)

    def add_at_index(self, index: int, val: int) -> None:
        if index == 0 and self.val is None:
            self.val = val
        elif index == 0:
            next_node = copy.deepcopy(self)
            self.next = next_node
            self.val = val
        else:
            node = self
            for i in range(index - 1):
                node = node.next
            next_node = node.next
            node.next = MyLinkedList(val)
            node.next.next = next_node

    def delete_at_index(self, index: int) -> None:
        if index == 0 and self.next is None:
            self.val = None
        elif index == 0:
            self.val = self.next.val
            self.next = self.next.next
        else:
            node = self
            for i in range(index - 1):
                node = node.next

            if node is None:
                return
            elif node.next is None:
                return
            elif node.next.next is None:
                node.next = None
            else:
                node.next = node.next.next

    def lst_print(self):
        node = self
        lst = []
        while node is not None:
            lst.append(node.val)
            node = node.next
        print(lst)


obj = MyLinkedList(0)

for i in range(1, 100, 11):
    obj.add_at_tail(i)

for i in range(-1, -100, -11):
    obj.add_at_head(i)

obj.lst_print()
