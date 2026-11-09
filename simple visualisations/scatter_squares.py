import matplotlib.pyplot as plt

x_values = range(1 , 1001)
y_values = [x**2 for x in x_values]

#plt.style.use('_mpl-gallery')
fig , ax = plt.subplots()
#creating a scatter plot
ax.scatter(x_values , y_values , s = 10 , c = y_values , cmap = plt.cm.plasma)
#settting title and labels
ax.set_title('Square Values')
ax.set_xlabel('x values')
ax.set_ylabel('y values')
#set the range foreach axis
ax.axis([0 , 1100 , 0 , 1100000])
#plt.savefig('"simple visualisations"/square plot.png' , bbox_inches = 'tight')
plt.show()