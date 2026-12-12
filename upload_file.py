from Google import Create_Service 
import os
from googleapiclient.http import MediaFileUpload
import mimetypes
import argparse

CLIENT_SECRET_FILE = 'credentials.json' 
API_NAME  = 'drive'
API_VERSION = 'v3'
SCOPES = ['https://www.googleapis.com/auth/drive'] 


def main():
    parser = argparse.ArgumentParser(description="Этот скрипт позволяет загружать файлы на гугл диск и обновлять уже загруженные файлы")
    parser.add_argument("-i", "--id", help="Введите id папки", default='1gBPOPeLLMehRUTy8jCutvyGiR-YF3KJp')
    args = parser.parse_args()
    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
    results = service.files().list(
        fields="files(id, name)",
        q=f"'{args.id}' in parents").execute()
    existing_files = {
        item["name"]: item["id"]
        for item in results.get("files", [])
    }

    for root, dirs, files in os.walk('Google'):
        for name in files:
            file_path = os.path.join(root, name)
            folder_id = '1gBPOPeLLMehRUTy8jCutvyGiR-YF3KJp'
            mime_type, _ = mimetypes.guess_type(file_path)
            if mime_type is None:
                mime_type = 'application/octet-stream'
            file_metadata = {
                    'name': name,
                    'parents': [folder_id]
                }
            media = MediaFileUpload(file_path, mimetype=mime_type, resumable=True)
            if name in existing_files:
                service.files().update(fileId=existing_files[name],media_body=media).execute()
                print(f"Файл {name} обновлён")
            else:
                service.files().create(body=file_metadata, media_body=media, fields='id').execute()
                print(f"Файл {name} загружен")


if __name__=='__main__':
    main()
