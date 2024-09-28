from google.cloud import storage
from google.api_core.retry import Retry
from google.api_core.exceptions import RetryError

import json
import os
import random
import pickle
import time
from io import BytesIO
import hashlib
import random
import string



os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = './key/flask-325405-c64b2909a70a.json'

def generateRandomStr():

    str = random.sample(string.ascii_letters + string.digits, 32)
    #print(''.join(str))


def generateHash(Id,Pw):
    #Id = "nin"
    #Pw = "123"
    hashId = hashlib.md5(Id.encode("utf-8")).hexdigest()
    hashPw= hashlib.md5(Pw.encode("utf-8")).hexdigest()
    temp = hashId + hashPw
    return temp





class MiniSQL():

    def __init__(self, bucketname):
        # 设置超时（以秒为单位）
        timeout = 5
        
        # 创建一个重试选项对象，设置超时及最大尝试次数。
        self.retry_opts = Retry(deadline=timeout, predicate=lambda _: False)
        #print(self.retry_opts)

        self.storage_client = storage.Client()
        self.bucketName = bucketname
        self.myBucket = self.storage_client.get_bucket(bucketname)

    def public_make_blob_public(self,fileAddress):

        blob =self.myBucket.blob(str(fileAddress))   
        blob.make_public() 
        return(blob.public_url)

    def uploadFile(self,fileName,data):

        #bucket = storage_client.get_bucket("mu_img_public")
        blob =self.myBucket.blob(str(fileName))  
        blob.upload_from_file(data)

    def uploadFromFilename(self,fileName,path):

        #bucket = storage_client.get_bucket("mu_img_public")
        blob =self.myBucket.blob(str(fileName))  
        blob.upload_from_filename(path)

    def uploadXls(self,fileName,data):

        #bucket = storage_client.get_bucket("mu_img_public")
        blob =self.myBucket.blob(str(fileName))  
        blob.upload_from_file(data,content_type='application/vnd.ms-excel')

    def uploadFile_fromImage(self,path,ImageData_bytes):

        c = BytesIO(ImageData_bytes)

        blob = self.myBucket.blob(str(path))        
        blob.upload_from_file(c)
  


    def downloadData(self,filename):
        
        try:
            blob = self.myBucket.blob(str(filename))
            f = blob.download_as_string(retry=self.retry_opts,timeout=300)
            f = str(f, encoding="utf-8")
            json = eval(f) 
            return json
        except RetryError:
            return(0)

    def uploadData(self,fileName,data):

        blob = self.myBucket.blob(str(fileName))  
        a = json.dumps(data)
        blob.upload_from_string(a,timeout=300)
        del a
        del data

    def deleteData(self,fileName):
   
        blob = self.myBucket.blob(str(fileName))  
        blob.delete()


    
            
if __name__ == '__main__':

    minisql = MiniSQL("chatgpt_memory")
    filename = "demo-shu/banner_"+str(int(time.time()))+".png"
    file_path = "./img/1.jpg"

    minisql.uploadFromFilename(filename,file_path) 
    bannerUrl = minisql.public_make_blob_public(filename)   
    print(bannerUrl)
    



    