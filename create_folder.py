from Google import Create_Service
import argparse

CLIENT_SECRET_FILE = 'credentials.json' 
API_NAME  = 'drive' 
API_VERSION = 'v3'
SCOPES = ['https://www.googleapis.com/auth/drive'] 


def main():
    parser = argparse.ArgumentParser(description="Этот скрипт позволяет создать папку на гугл диске внутри родительской папки")
    parser.add_argument("-n", "--name", help="Введите имя папки", default='python')
    parser.add_argument("-i", "--id", help="Введите id родительской папки", default='1rQJ1Z1-D2oeDHqTc1r2Zb5I1QHaWA5XJ')
    args = parser.parse_args()
    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
    file_metadata = {
        'name': args.name,
        'mimeType': 'application/vnd.google-apps.folder',
        "parents": [args.id]
    }
    service.files().create(body=file_metadata).execute()


if __name__=='__main__':
    main()