import csv
from datetime import datetime
import matplotlib.pyplot as plt
#from pathlib import Path

#current_dir = Path(__file__).parent
#print(current_dir)
filename = "temperatures/data/death_valley_2018_simple.csv"
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)
    for index , column_header in enumerate(header_row):
        print(index , column_header)

    highs = []
    lows = []
    dates = []
    for row in reader:
        date = datetime.strptime(row[2] , "%Y-%m-%d")
        try:
            high = int(row[4])
            low = int(row[5])
        except ValueError:
            print(f"Missing temoerature in {date}")
        else:
            highs.append(high)
            lows.append(low)
            dates.append(date)

plt.style.use('classic')
fig , ax = plt.subplots()
ax.plot(dates , highs , c = "red" , alpha = 0.5)
ax.plot(dates , lows , c = "blue" , alpha = 0.5)
ax.fill_between(dates , highs , lows , facecolor = "orange" , alpha = 0.1)

ax.set_title("Daily high and low temperatures in Death Valley, California - 2018" , fontsize = 20)
ax.set_xlabel("Dates" , fontsize = 14)
ax.set_ylabel("Temperature(F)" , fontsize = 14)
ax.tick_params(axis = 'both' , which = 'major' , labelsize = 10)

fig.autofmt_xdate()

plt.savefig("temperatures/death_valley_highs_lows.png")
plt.show()