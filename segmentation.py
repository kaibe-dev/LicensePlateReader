import numpy as np
from skimage.transform import resize
from skimage import measure
from skimage.measure import regionprops
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import cca2

# license plate is usually below the headlights
license_plate = np.invert(max(
    zip(cca2.plate_objects_coordinates, cca2.plate_like_objects), 
    key=lambda pair: pair[0][0])[1])

labelled_plate = measure.label(license_plate)
fig, ax1 = plt.subplots(1)
ax1.imshow(cca2.plate_like_objects[2], cmap="gray")

min_height, max_height, min_width, max_width = 0.35*license_plate.shape[0], 0.60*license_plate.shape[0], 0.05*license_plate.shape[1], 0.15*license_plate.shape[1]

characters = []
counter = 0
column_list = []

for region in regionprops(labelled_plate):
    y0, x0, y1, x1 = region.bbox
    region_height = y1 - y0
    region_width = x1 - x0

    if min_height <= region_height <= max_height and min_width <= region_width <= max_width:
        region_of_interest = license_plate[y0:y1, x0:x1]

        rect_border = patches.Rectangle((x0, y0), x1 - x0, y1 - y0, edgecolor="red", linewidth=2, fill=False)
        resized_char = resize(region_of_interest, (20, 20))
        characters.append(resized_char)
        ax1.add_patch(rect_border)
        column_list.append(x0)

plt.show()