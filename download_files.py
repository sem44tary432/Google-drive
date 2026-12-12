from Google import Create_Service 
from googleapiclient.http import MediaIoBaseDownload
import io
import argparse

CLIENT_SECRET_FILE = 'credentials.json'
API_NAME  = 'drive'
API_VERSION = 'v3' 
SCOPES = ['https://www.googleapis.com/auth/drive'] 


def main():
    parser = argparse.ArgumentParser(description="Этот скрипт позволяет скачать файлы с гугл диске в вашу папку на компьютере")
    parser.add_argument("-i", "--id", help="Введите id папки", default='1gBPOPeLLMehRUTy8jCutvyGiR-YF3KJp')
    args = parser.parse_args()
    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
    results = service.files().list(
        pageSize=5, 
        fields="nextPageToken, files(id, name, mimeType, parents, createdTime)",
        q=f"'{args.id}' in parents").execute()
    for result in results['files']:
        file_name = result['name']
        file_id = result['id']
        print(file_name, file_id)
        request = service.files().get_media(fileId=file_id)
        fh = io.FileIO(file_name, 'wb')
        downloader = MediaIoBaseDownload(fh, request)
        done = False
        while done is False:
            status, done = downloader.next_chunk()


if __name__=='__main__':
    main()
