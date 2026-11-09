import matplotlib.pyplot as plt
from random_walk.random_walk import RandomWalk
while True:
    rw = RandomWalk(50000)
    rw.fill_walk()

    plt.style.use('classic')
    fig , ax = plt.subplots(figsize = (15 , 9) , dpi = 96)
    points_number = range(rw.num_points)
    ax.scatter(rw.x_values , rw.y_values , s = 1 , c = points_number , cmap = plt.cm.Blues , edgecolors = 'none')

    #Emphasize the first and last point
    ax.scatter(0 , 0 , s = 30 , c = 'green' , edgecolors = 'none')
    ax.scatter(rw.x_values[-1] , rw.y_values[-1] , s = 30 , c = 'red' , edgecolors = 'none')

    ax.set_title('Random Walk')
    ax.set_xlabel('x values')
    ax.set_ylabel('y values')

    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)
    plt.show()
    keep_running = input("Want to make another Random Walk (y/n)? ")
    if keep_running.lower() == 'n':
        break
