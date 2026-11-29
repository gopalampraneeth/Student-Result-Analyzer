import json
import os

class Filehandler:
    def __init__(self,file_path='student.json'):
        self.file=file_path
    def save(self,data):
        with open(self.file,'w') as file:
            json.dump(data,file,indent=4)
    def load(self):
        if not os.path.exists(self.file):
            return []
        try:
            with open(self.file,'r') as file:
                return json.load(file)
        except  json.JSONDecodeError:
            return []