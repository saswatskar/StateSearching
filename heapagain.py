class Maxheap :
    def __init__(self) :
        arr = []

    def is_empty(self) :
        return len(self.arr) == 0

    def lchild(self , i) :
        if 2*i+1 >= len(self.arr) :
            return None
        return self.arr[2*i+1]

    def rchild(self , i) :
        if 2*i+2 >= len(self.arr) :
            return None
        return self.arr[2*i+2]

    def parent(self , i) :
        if i==0 :
            return None

        return self.arr[(i-1)//2]

    def _sift_down(self , i) :
        if self.lchild(i) is None : 
            return 
        elif self.rchild(i) is None :
            if self.arr[i] < self.lchild[i] :
                self.arr[i] , self.arr[2*i+1] = self.arr[2*i+1] , self.arr[i]
                self._sift_down(2*i+1)
            else :
                return
        else : 
            r = self.rchild(i)
            l = self.lchild(i)
            #swap with the highest of r and l 
            if r>l :
                if r>self.arr[i] :
                    self.arr[i] , self.arr[2*i+2] = self.arr[2*i+2] , self.arr[i]
                    self._sift_down(2*i+2)
                else :
                    return
            else :
                if l>self.arr[i] :
                    self.arr[i] , self.arr[2*i+1] = self.arr[2*i+1] , self.arr[i]
                    self._sift_down(2*i+1)
                else :
                    return             

    def _sift_up(self , i) :
        if i==0 : 
            return
        if self.parent(i) < self.arr[i] :
            self.arr[(i-1)//2] , self.arr[i] = self.arr[i] , self.parent(i)
            self._sift_up((i-1)//2)
        else :
            return

    def insert(self , x) :
        self.arr.append(x)
        self._sift_up(len(self.arr) - 1)

    @classmethod
    def from_list(cls, L):
        """Creates a MaxHeap from a list in O(n) time."""
        heap = cls()
        heap.arr = list(L)
        n = len(heap.arr)

        # Start from last non-leaf node down to root
        for i in range((n - 1) // 2, -1, -1):
            heap._sift_down(i)

        return heap
