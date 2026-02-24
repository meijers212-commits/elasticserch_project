import requests

class MongoLoaderClient:
    def __init__(self, url):
        self.url = url

    def upload_binary(self, binary_data, file_name):
        try:
            files = {'file': (file_name, binary_data)}
            response = requests.post(self.url, files=files)
            return response.status_code
        except Exception as e:
            print(f"MongoLoader Error: {e}")
            return None
        


        
        
        
        
        
