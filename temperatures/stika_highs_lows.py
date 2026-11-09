import csv
import matplotlib.pyplot as plt
from datetime import datetime

filename = "data/sitka_weather_2018_simple.csv"
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)
    #print(header_row)
    #for index, column_header in enumerate(header_row):
    #   print(index , column_header)

    #get high tempratures from this file
    highs = []
    dates = []
    lows = []
    for row in reader:
        high = int(row[5])
        highs.append(high)
        low = int(row[6])
        lows.append(low)
        date = datetime.strptime(row[2] , "%Y-%m-%d")
        dates.append(date)


#visualising data (plot high temprature)
plt.style.use('classic')
fig , ax = plt.subplots()
ax.plot(dates , highs , c = 'red' , alpha = 0.5)
ax.plot(dates , lows , c = 'blue' , alpha = 0.5)
ax.fill_between(dates , highs , lows , facecolor = 'orange' , alpha = 0.1)

#format plot
ax.set_title("Daily high and low tempratures, 2018, Stika" , fontsize = 14)
ax.set_xlabel("Date" , fontsize = 12)
ax.set_ylabel("Temprature(F)" , fontsize = 12)
ax.tick_params(axis = 'both' , which = 'major' , labelsize = 10)

fig.autofmt_xdate()

#plt.savefig('temperatures/stika_highs&lows_daytoday_for_a_year(shaded_area_in_between).png')
plt.show()