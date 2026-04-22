
from collections import deque
class TreeNode :

    def __init__(self , value , right=None , left=None) :
        self._right =right
        self._left = left
        self._value = value

    def is_leaf(self) :
        return self._right is None and self._left is None
    

class BinaryTree : 

    def __init__(self , root_data) :
        self._root = TreeNode(root_data)
    
    @classmethod
    def from_node(cls , node) :
        return cls(node)
    
    
    def is_empty(self) :
        return self._root is None
    
    def _height(self , node) :
        if node.is_leaf() : 
            return 0
        return 1 + max(self._height(node._left) , self._height(node._right))
    
    def _size(self , node) :
        if node.is_leaf() :
            return 1 
        return 1 + self._size(node._left) + self._size(node._right)
    
    def _inorder(self , node) :
        if node.is_leaf() :
            return [node._value]
        
        return self._inorder(node._left) + [node._value] + self._inorder(node._right)
    
    def _postorder(self , node) :
        if node.is_leaf() :
            return [node._value]
        
        return self._postorder(node._left) + self._postorder(node._right) + [node._value]
    
    def _preorder(self , node) :
        if node.is_leaf() :
            return [node._value]
        
        return [node._value] + self._preorder(node._left) + self._preorder(node._right)
    
    def _levelorder(self , node) :
        if node is None : 
            return []
        queue = deque()
        queue.append(node)
        current = None 
        returning_list = []
        while queue : 
            current = queue.popleft()
            if current._left : 
                queue.append(current._left)
            if current._right :
                queue.append(current._right)
            
            returning_list += [current]
        
        return returning_list
        
        
    
    #----structure queries---
    def is_empty(self): return self._root is None
    def height(self): return self._height(self._root)
    def size(self): return self._size(self._root)
    def __len__(self): return self.size()
    
    #----traversals (each returns a list)---
    def inorder(self): return self._inorder(self._root)
    def preorder(self): return self._preorder(self._root)
    def postorder(self): return self._postorder(self._root)
    def levelorder(self): return self._levelorder(self._root)

class BST(BinaryTree) :

    def __init__(self) :
        super().__init__()
    
    def _insert(self , node , data) :
        if node is None : 
            return TreeNode(data)
        
        if data >= node._value :
            node._right = self._insert(node._right , data) 
        else : 
            node._left = self._insert(node._left , data)
        return node
    
    def _search(self , node , data) :
        if node is None : 
            return False
        if node._value == data :
            return True
        
        if data < node._value : 
            return self._search(node._left , data)
        return self._search(node._right , data)
    ##------------------public interface---------------------
    def insert(self , data) :
        self._root = self._insert(self._root , data)
    
    def __contains__(self , data) :
        return self._search(self._root , data)
    
    def minimum(self) :

        if self._root is None : 
            raise ValueError("No tree only")
        
        current = self._root
        while current._left is not None :
            current = current._left
        return current._value
    
    def maximum(self) :
        if self._root is None : 
            raise ValueError("No tree only")
        
        current = self._root
        while current._right is not None : 
            current = current._right
        
        return current._value
    
    def _delete(self,node,data) :

        if node is None : 
            return None
        
        if node._value < data :
            node._right =  self._delete(node._right , data)
        elif node._value > data :
            node._left = self._delete(node._left , data)
        else : 
            if node.is_leaf() :
                return None
            
            if node._right is None :
                return node._left
            if node._left is None :
                return node._right
            
            #only case left is when node is normal and nodevalue is data
            node._value = self.minimum(node._right)
            self._delete(node._right , data)

class NaryTreeNode :

    def __init__(self , value , following) :
        self._value = value
        self._subtrees = following
    
    def add_children(self , narytree) :
        self._subtrees.append(narytree)
    
    def remove_child(self , narytree) :
        self._subtrees.remove(narytree)
    
    def is_leaf(self) :
        return len(self._subtrees) == 0

    def degree(self) :
        return len(self._subtrees)
    
    def __repr__(self):
        return f"NaryTreeNode({self._value}, children={len(self._subtrees)})" 
    
    

        


    
