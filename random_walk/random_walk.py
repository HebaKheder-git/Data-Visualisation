from random import choice

class RandomWalk:
    """a class that crreates random walks"""

    def __init__(self , num_points=5000):
        """initializes the attributes of a random walk"""

        self.num_points = num_points
        #setting the starting point which is always (0,0)
        self.x_values = [0]
        self.y_values = [0]

    def fill_walk(self):
        """creates the steps in the random walk"""

        #looping until the number of points is filled
        while len(self.x_values) < self.num_points:
            #gettimg the x step
            x_direction = choice([-1 , 1])
            x_distance = choice([0 , 1 ,2 , 3 , 4])
            x_step = x_direction * x_distance
            #getting the y step
            y_direction = choice([-1 , 1])
            y_distance = choice([0 , 1 , 2 , 3 , 4])
            y_step = y_direction * y_distance
            # if the step goes no where ignore it
            if x_step == 0 and y_step == 0:
                continue
            #starting the step from the last step
            x = x_step + self.x_values[-1]
            y = y_step + self.y_values[-1]
            #adding the step values tho the random walk values
            self.x_values.append(x)
            self.y_values.append(y)