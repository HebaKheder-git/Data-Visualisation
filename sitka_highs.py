import csv
import matplotlib.pyplot as plt

filename = "data/sitka_weather_07-2018_simple.csv"
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)
    #print(header_row)
    #for index, column_header in enumerate(header_row):
    #   print(index , column_header)

    #get high tempratures from this file
    highs = []
    for row in reader:
        high = int(row[5])
        highs.append(high)

    print(highs)

#visualising data (plot high temprature)
plt.style.use('classic')
fig , ax = plt.subplots()
ax.plot(highs , c = 'red')

#format plot
ax.set_title("Daily high tempratures. July 2018, Stika" , fontsize = 14)
ax.set_xlabel("" , fontsize = 12)
ax.set_ylabel("Temprature(F)" , fontsize = 12)
ax.tick_params(axis = 'both' , which = 'major' , labelsize = 10)

plt.savefig('stika_highs.png')
plt.show()