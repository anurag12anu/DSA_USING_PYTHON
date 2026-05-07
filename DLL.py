class Node:
    def __init__(self, item=None, prev=None, next=None):
        self.item = item
        self.prev = prev
        self.next = next


class DLL:
    def __init__(self, start=None):
        self.start = start

    def is_empty(self):
        return self.start is None

    # Insert at beginning
    def insert_at_start(self, data):
        n = Node(data, None, self.start)
        if self.start is not None:
            self.start.prev = n
        self.start = n

    # Insert at last
    def insert_at_last(self, data):
        n = Node(data)
        if self.is_empty():
            self.start = n
        else:
            temp = self.start
            while temp.next is not None:
                temp = temp.next
            temp.next = n
            n.prev = temp

    # Search element
    def search(self, data):
        temp = self.start
        while temp is not None:
            if temp.item == data:
                return temp
            temp = temp.next
        return None

    # Insert after a given node
    def insert_after(self, temp, data):
        if temp is not None:
            n = Node(data, temp, temp.next)
            if temp.next is not None:
                temp.next.prev = n
            temp.next = n

    # Print list
    def print_list(self):
        temp = self.start
        while temp is not None:
            print(temp.item, end=' ')
            temp = temp.next
        print()

    # Delete first node
    def delete_first(self):
        if self.start is not None:
            if self.start.next is not None:
                self.start.next.prev = None
            self.start = self.start.next

    # Delete last node
    def delete_last(self):
        if self.start is None:
            return
        elif self.start.next is None:
            self.start = None
        else:
            temp = self.start
            while temp.next is not None:
                temp = temp.next
            temp.prev.next = None

    # Delete specific item
    def delete_item(self, data):
        if self.start is None:
            return

        temp = self.start

        # If first node
        if temp.item == data:
            self.delete_first()
            return

        while temp is not None:
            if temp.item == data:
                if temp.next is not None:
                    temp.next.prev = temp.prev
                if temp.prev is not None:
                    temp.prev.next = temp.next
                return
            temp = temp.next

    # Iterator support
    def __iter__(self):
        return DLLIterable(self.start)


class DLLIterable:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if not self.current:
            raise StopIteration
        data = self.current.item
        self.current = self.current.next
        return data
    
mylist = DLL()

mylist.insert_at_start(20)
mylist.insert_at_start(10)
mylist.insert_at_last(30)
mylist.insert_after(mylist.search(20), 25)

mylist.delete_item(30)

for x in mylist:
    print(x, end=' ')