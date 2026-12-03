import matplotlib.pyplot as plt

class Grid:
    def __init__(self,first_step): #future reference: add rule string variable
        self.state = first_step
        # initialise rule library {"rule27": [array of 8 ints]"
    def getState(self):
        return self.state
        
    def setState(self,changed_step):
        self.state = changed_step

    def nextState(self): #add rule library
        current_state = self.getState()
        next_state = []
        
        
        for i in range(len(current_state)):
            current_index = (i) % len(current_state)
            previous_index = (i-1)% len(current_state)
            next_index = (i+1) % len(current_state)

            current = current_state[current_index]
            previous = current_state[previous_index]
            next = current_state[next_index]

            

            if previous == 0 and current == 0 and next == 0: next_state.append(1) #<-  use library 
                
            elif previous == 0 and current == 1 and next == 1: next_state.append(1) 
                
            elif previous == 1 and current == 0 and next == 1: next_state.append(0)
                
            elif previous == 0 and current == 0 and next == 1: next_state.append(1)
                
            elif previous == 1 and current == 1 and next == 0: next_state.append(0)
                
            elif previous == 0 and current == 1 and next == 0: next_state.append(0)
                
            elif previous == 1 and current == 0 and next == 0: next_state.append(1)
                
            elif previous == 1 and current == 1 and next == 1: next_state.append(0)
        
            
            
            
        self.setState(next_state)

        # add draw function as part of object
                    
g = Grid([0,0,0,1,0,0,0,1])
print(g.getState())

full_list = []
for i in range(10):
    full_list.append(g.getState())
    g.nextState()

    

print(full_list)
plt.imshow(full_list)
plt.show()