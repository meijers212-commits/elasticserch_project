from GridFSConfig import GridFsconfig


conn = GridFsconfig()

def save_files_to_mongo(file):

        bucket = conn.get_mongo_gridfs_connaction()
        
        file_id = bucket.upload_from_stream(filename=file.filename, source=file.file)
        
        images_ids = {'image_name':file.filename, 
                'image_id_mongo':str(file_id)}
        
        return images_ids