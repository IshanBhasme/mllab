
# Step 1: Import necessary libraries
from tensorflow import keras
from keras.applications.efficientnet import decode_predictions
from tensorflow.keras.preprocessing import image

import matplotlib.pyplot as plt
import numpy as np
import PIL

# Step 2: Load the image
# Store image in a folder or Google Drive
path = '/content/Black_bear_large.jpg'

img = PIL.Image.open(path)

# Resize image to 224 x 224
img = img.resize((224, 224))

# Step 3: Convert image into NumPy array
# Add one dimension at 0 to treat single image as a batch
img_batch = np.expand_dims(img, 0)

# Step 4: Load the pre-trained EfficientNetV2B0 model
# include_top=True includes the default classifier head

effnet = keras.applications.EfficientNetV2B0(
    weights='imagenet',
    include_top=True
)

# Step 5: Predict the image class
pred = effnet.predict(img_batch)

# Step 6: Display image with predicted class and confidence
plt.imshow(img)

plt.title(
    f'Class: {decode_predictions(pred)[0][0][1]}\n'
    f'Confidence: {decode_predictions(pred)[0][0][2]*100}%'
)

plt.show()
