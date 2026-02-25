

class animal : 
    alive = True

    def eat(self) :
        print("this animal eats")
    
    def sleep(self) :
        print(f"this {object} is sleeping")

class rabbit(animal) :
    pass

class hawk(animal) :
    pass
class fish(animal) :
    pass

rabbit = rabbit()
fish = fish()
hawk = hawk()

rabbit.sleep()