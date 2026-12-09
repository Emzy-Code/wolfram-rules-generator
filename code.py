import matplotlib.pyplot as plt
print(f"{27:08b}")
class Grid:
    def __init__(self,first_step,num): #future reference: add rule string variable
        self.state = first_step
        self.num = f"{num:08b}"
  
    def getState(self):
        return self.state
        
    def setState(self,changed_step):
        self.state = changed_step

    def nextState(self): 
        current_state = self.getState()
        num = self.num
        next_state = []
        
        
        for i in range(len(current_state)):
            current_index = (i) % len(current_state)
            previous_index = (i-1)% len(current_state)
            next_index = (i+1) % len(current_state)

            current = current_state[current_index]
            previous = current_state[previous_index]
            next = current_state[next_index]

            

         
            if previous == 1 and current == 1 and next == 1: next_state.append(int(num[0])) #1
            elif previous == 1 and current == 1 and next == 0: next_state.append(int(num[1])) #2  
            elif previous == 1 and current == 0 and next == 1: next_state.append(int(num[2]))  #3
            elif previous == 1 and current == 0 and next == 0: next_state.append(int(num[3])) #4
            elif previous == 0 and current == 1 and next == 1: next_state.append(int(num[4])) #5     
            elif previous == 0 and current == 1 and next == 0: next_state.append(int(num[5])) #6
            elif previous == 0 and current == 0 and next == 1: next_state.append(int(num[6])) #7
            elif previous == 0 and current == 0 and next == 0: next_state.append(int(num[7])) #8
        
            
            
            
        self.setState(next_state)

        # add draw function as part of object
                    
g = Grid([0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0],27)


full_list = []
for i in range(50):
    full_list.append(g.getState())
    g.nextState()

    

print(full_list)
plt.imshow(full_list)
plt.show()