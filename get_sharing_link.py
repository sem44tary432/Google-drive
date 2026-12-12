from Google import Create_Service 
import argparse

CLIENT_SECRET_FILE = 'credentials.json'
API_NAME  = 'drive'
API_VERSION = 'v3' 
SCOPES = ['https://www.googleapis.com/auth/drive'] 


def main():
    parser = argparse.ArgumentParser(description="Этот скрипт позволяет получить ссылки на доступ к файлам")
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
        response_share_link = service.files().get(fileId =file_id,fields='webViewLink').execute()
        print(response_share_link['webViewLink'])


if __name__=='__main__':
    main()