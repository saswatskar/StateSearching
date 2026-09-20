
class Heap : 
    def __init__(self) :
        self.array = []
    
    def _left_child(self , i) :
        if 2*i+1 < len(self.array): 
            return self.array[2*i + 1]
        else :
            return None
    
    def _right_child(self , i) :
        if 2*i+2 < len(self.array) : 
            return self.array[2*i + 2]
        else :
            return None
    
    def _parent(self , i) :
        return self.array[(i-1)//2]
    
    def is_empty(self) :
        return len(self.array) == 0
    
    def peek(self) :
        if self.is_empty() : raise IndexError("empty heap")
        return self.array[0]
    

    def _sift_up(self , index) :
        while self._parent(index) > self.array[index] and index>=0 :
            self.array[(index-1)//2] , self.array[index] = self.array[index] , self.array[(index-1)//2]
            index = (index-1)//2
    
    def insert(self , value) :
        self.array.append(value)
        self._sift_up(len(self.array)-1)
    
    def _sift_down(self , index) :
        if self._left_child(index) is None :
            return
        elif self._right_child(index) is None : 
            if self._left_child(index) > self.array[index] :
                self.array[2*index+1] , self.array[index] = self.array[index] , self._left_child(index)
                self._sift_down(2*index+1) 
            else :
                return 
        else : 
            a = self._left_child(index)
            b = self._right_child(index)
            if a>b :
                if self.array[index] <= b :
                    return
                self.array[2*index+2] , self.array[index] = self.array[index] , self._right_child(index)
                self._sift_down(2*index+2)
            else : 
                if self.array[index] <= a :
                    return
                self.array[2*index+1] , self.array[index] = self.array[index] , self._left_child(index)
                self._sift_down(2*index+1)

    def extract_min(self) :
        if self.is_empty() : raise IndexError("empty heap")
        a = self.array[0]
        self.array[0] = self.array.pop()
        self._sift_down(0)
        return a
    

        

    

