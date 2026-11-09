from plotly import colors

for key in colors.PLOTLY_SCALES.keys():
    print(key)

for key ,value in colors.PLOTLY_SCALES.items():
    print(f"{key}: {value}\n")

#print(colors.PLOTLY_SCALES)