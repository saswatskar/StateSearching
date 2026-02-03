'''
wwe can represent a tree using nested lists , first element is value of node
second element is list of subsequent nodes 
if list of subsequent nodes = 0 , is leaf = true

'''

#basically a treee is [(value) , [tree1 , tree2]]
'''
label(tree)

branches(tree)

is_leaf(tree)

num_branches(tree)

replace_label(tree, new_label)
'''

def preorder(tree) :

    L = [tree[0]] 
    for subtree in tree[1] :
        L.extend(preorder(subtree))
    return L
    
def postorder(tree) :
    
    L = []
    for subtree in tree[1] :
        L.extend(postorder(subtree))
    L.append(tree[0])
    return L

def count_nodes(tree) :
    sum = 1
    for subtree in tree[1] : 
        sum+= count_nodes(subtree)
    return sum

def tree_map(f , tree) :
    returning_tree = [f(tree[0]) , []]
    for subtree in tree[1] :
        returning_tree[1].append(tree_map(f,subtree))
    
    return returning_tree

def tree_sum(tree) :
    sum = tree[0]
    for subtree in tree[1] :
        sum+= tree_sum(subtree)
    
    return sum

'''
tree contains :
its very simple , first ill check the current node if it has x , return trrue
otherwise if the trees linked to it have a true value then return true 
its just a complex "or" operation with many inputs
its more similar to max than sum
'''

def tree_contains(tree , x) :
    if tree[0] == x :
        return True
    else : 
        for subtree in tree[1] :
            if tree_contains(subtree,x) :
                return True
        return False 

'''
tree_all 
okay first of all , i have no idea if it is closer to min or max , since min and max are the same thing
with an inversed operator

but other than that its very similar to tree contains , its just a complex "and" operator 
its very much just "p(node) and tree_all(subtree) for all subtrees"
'''

def tree_all(tree , p) : #p is a predicate
    if p(tree[0]) == False :
        return False
    else :
        for subtree in tree[1] :
            if tree_all(subtree , p) == False :
                return False
        return True
    



    

def label(tree) :
    return tree[0]

def branches(tree) :
    return tree[1]

def is_leaf(tree) :
    if len(tree[1]) == 0 :
        return True
    
    return False

def num_branches(tree) :
    
    return len(tree[1])

def replace_label(tree , new_label) :

    return [new_label , tree[1]]




my_tree = ["node1" ,[["node2" , ["node4"]] , ["node3" , ["node5"]]]] 

chain_tree = ["a" , ["b" , ["c" , ["d" , []]]]]

wide_tree = ["a" , [["b" , []] , ["c", []] , ["d" , []]]]

mixed_tree = ["a" , [["b" , [["c" , []] , ["d" , []]]] , ["e" , [["f", []]]]]]

T1 = ["a", [
    ["b", []],
    ["c", [
        ["d", []]
    ]]
]]#valid tree -- every list contains a value followed by a list of trees

T2 = ["a", [
    ["b", ["c", []]],
    ["d", []]
]]#not valid tree -- the tree b is represented wrongly as it contains a tree 
#as its second element , it should contain a list of trees

T3 = ["a", [
    ["b", []],
    ["c", [
        "d"
    ]]
]]#no , subtree c has a list which contains only one element "d" which doesnt count as a subtree

T4 = ["a", [
    ["b", [
        ["c", []]
    ]]
]]#yes

T5 = ["a", []]#yes

print("yes")

print(preorder(mixed_tree))
print(postorder(mixed_tree))




