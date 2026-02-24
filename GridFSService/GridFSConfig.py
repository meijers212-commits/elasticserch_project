import os
from pymongo import MongoClient
import gridfs

class GridFsconfig:
    def __init__(self):
        
        self.MONGO_URL = os.getenv('MONGO_URL', 'mongodb://localhost:27017')
        self.MONGO_DB_NAME = os.getenv('MONGO_DB_NAME', 'images_db')
        self.GRIDFS_BUCKET_NAME = os.getenv('GRIDFS_BUCKET_NAME', 'text_images')

        # gridfs
        self.client = MongoClient(self.MONGO_URL)

        self.db = self.client[self.MONGO_DB_NAME]

        self.bucket = gridfs.GridFSBucket(self.db, bucket_name=self.GRIDFS_BUCKET_NAME)

    def get_mongo_gridfs_connaction(self):

        
        return self.bucket
    

    