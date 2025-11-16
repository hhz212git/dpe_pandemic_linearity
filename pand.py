class Board:
    def __init__(self, n, epicenter):
        """
        self: the Board object
        n: number of cities 
        epicenter: index position of epicenter
        """
        self.size = n #stores number of cities 
        self._epicenter = epicenter #stores index position of the epicenter 
        self.caseloads = [0] * n #sets baseline caseloads for all cities to 0 (i.e. [0,0,0,0])
        self.caseloads[epicenter] = 1 #sets caseload for the episcenter to 1 for the first move (i.e. [0,0,1,0]) 
    
    def spread(self):
        """
        self: the Board object
        requirement: The disease spreads. 
            Each city that either has a positive caseload or is directly next to a city with a postive case load increases its caseload by 1. 
            Other cities continue to have 0 caseload. 
        """
        n = self.size #get the number of cities 
        
        baseline_caseloads = self.caseloads #baseline caseloads before the disease starts spreading 
        new_caseloads = baseline_caseloads.copy() #create a copy of the baseline caseloads to loop through and update

        for i in range(n): #check each city one by one 
            left_positive = (i > 0 and baseline_caseloads[i-1]>0) #checks if left neighbor has a positive caseload
            self_positive = (baseline_caseloads[i]>0) #checks if the city that's being analyzed in the loop has a positive caseload
            right_positive = (i < n-1 and baseline_caseloads[i+1]>0) #checks if right neighbor has a positive caseload
            if left_positive or self_positive or right_positive: #if either neighbor city has a positive caseload or the city itself has a positive caseload...
                new_caseloads[i] += 1 #increase the caseload of that city by 1
            
            self.caseloads = new_caseloads #replace the old caseloads with the updated caseloads so that the board is ready for the next move 

    def move(self, inspected_city):
        """
        self: the Board object
        inspected_city: the index position of the city to inspect
        requirement: A method, move, that takes a single arguement, the number of a city to inspect.
            This method must execute both parts of the timestep (inspection and disease spread)
            then return the caseload discoverec in the inspection step. 
        """
        value = self.caseloads[inspected_city] #(1) inspection: read the caseload at this city
        self.spread()                          #(2) spread: update the board for the next timestep after the disease spreads
        return value                           #(3) return the observed value before the spread 

class Solver:
    def __init__(self, board):
        """
        self: the Solver object. stores state about the solving process 
        board: passes information on the board object that gets created 
        requirements: A constructor that includes one argument: a Board instance to be solved
        """
        self.board = board #store the board object inside the solver object for access later
    
    def solve(self):
        """
        self: the solver object.
        requirements: A method, solve, that takes no arguments. 
            This method must interact with the Board instance only by checking the size attribute and calling the move method.
            No other interaction is allowed. 
            The solve method should do this until the location of the epicenter has been deduced and then return the location.
        """
        step = 0 #initialize step counter to keep track of the number of moves made

        while True: #while loop because we don't know how many steps it will take to find the epicenter
            value = self.board.move(0) # look only at city 0

            if value > 0: #check if caseload at city 0 is positive
                epicenter = step + 1 - value #if so, then compute the epicenter index. Formula is designed to handle the situation where the epicenter is at index 0    

                return epicenter #return the epicenter index when found
            
            step += 1 #if caselode is not positive, increment step counter and repeat the process
        

    