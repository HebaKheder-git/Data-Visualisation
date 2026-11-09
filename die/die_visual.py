from plotly.graph_objs import Bar,Layout
from plotly import offline

from die import Die

#creating two 6-sided dice
die1 = Die()
die2 = Die(10)

#stores the results of rolling the die
results = []
for roll_num in range(50_000):
    result = die1.roll() + die2.roll()
    results.append(result)

#calculates the frequency of each side 
frequencies = []
max_result = die1.num_sides + die2.num_sides
for value in range(2 , max_result + 1):
    frequency = results.count(value)
    frequencies.append(frequency)

print(frequencies)


#visualising the frequencies
x_values = list(range(2 , max_result + 1))
data = [Bar(x = x_values , y = frequencies)]
#configuring both axes
x_axis_config = {'title' : 'Result' , 'dtick' : 1}
y_axis_config = {'title' : 'result frequency'}
my_layout = Layout(title = 'Showing the result frequencies of rolling two dice, one 6-sided and the other 10-sided 50,000 times' , xaxis = x_axis_config , yaxis = y_axis_config)
offline.plot({'data': data , 'layout' : my_layout} , filename = 'die/two_6D10D.html')
