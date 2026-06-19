import colorgram

colors = colorgram.extract("image.jpg", 30)

color_tuples = []

for color in colors:
    color_tuples.append((color.rgb.r, color.rgb.g, color.rgb.b))

print(color_tuples)


