import os
import segmentation
from joblib import load

current_dir = os.path.dirname(os.path.realpath(__file__))
model_dir = os.path.join(current_dir, 'models/svc/svc.pkl')
model = load(model_dir)

classification_result = []
for character in segmentation.characters:
    character = character.reshape(1, -1)
    result = model.predict(character)
    classification_result.append(result)

print(classification_result)

plate_string = ""
for prediction in classification_result:
    plate_string += prediction[0]

print(plate_string)

colum_list_copy = segmentation.column_list[:]
segmentation.column_list.sort()
rightplate_string = ''
for character in segmentation.column_list:
    rightplate_string += plate_string[colum_list_copy.index(character)]

print(rightplate_string)