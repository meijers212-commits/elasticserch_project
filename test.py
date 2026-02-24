import easyocr
import warnings
import os 
import cv2
from uuid import uuid1

warnings.filterwarnings('ignore')

FOLDER_PATH = r'data\tweet_images'

reader = easyocr.Reader(['en'], gpu=False) # this needs to run only once to load the model into memory

for file in os.listdir(FOLDER_PATH):
    if file.lower().endswith(('.png', '.jpg', '.jpeg')):

        file_path = os.path.join(FOLDER_PATH, file)

        result = reader.readtext(file_path, detail=0)
        fule_text = " ".join(result)

        with open(file_path, 'rb') as f:
            file_in_binary = f.read()

        file_size_bytes = os.path.getsize(file_path)

        name, extension = os.path.splitext(file)

        image = cv2.imread(file_path)

        if image is not None:
            height, width, channels = image.shape

        file_dict = {'image_id':str(uuid1()) ,
                    'image format':extension,
                    'height':height,
                    'width':width,
                    'channels':channels,
                    'text':fule_text,
                    'file_in_binary':file_in_binary
                    }

        
