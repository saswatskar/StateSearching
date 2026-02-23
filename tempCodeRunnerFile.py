
class linked_list : 

    def __init__(self , value , next : linked_list) :
        self.value = value
        self.next = next

    def printlist(self) :
        if self.next ==None : 
            return [self.value]
        else : 
            return [self.value] + linked_list.printlist(self.next)
    


a = linked_list(2 , None)
b = linked_list(3,a)
c = linked_list(4,b)

print(linked_list.printlist(a))
print(linked_list.printlist(b))
print(linked_list.printlist(c))