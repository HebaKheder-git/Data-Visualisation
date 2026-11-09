import matplotlib.pyplot as plt

input_values = [1 , 2 , 3 , 4 , 5 ]
squares = [1 , 4 , 9 , 16 , 25]
#print(plt.style.available)
plt.style.use('_mpl-gallery')
fig ,ax = plt.subplots()
#creates a scatter plot
ax.scatter(input_values , squares , s = 200)
#creates a line plot
#ax.plot(input_values , squares , linewidth = 3)
#set chart title an labels
ax.set_title("Square numbers" , fontsize = 24 )
ax.set_xlabel("input numbers" , fontsize = 10)
ax.set_ylabel("square numbers" , fontsize = 10)
#set size of tick labels
ax.tick_params(axis = 'both', labelsize = 14 )
plt.show()