import gspread
from oauth2client.service_account import ServiceAccountCredentials

def open_spreadsheet(token_filename, sheet_name):
    """Open a Google Spreadsheet using service account credentials."""
    # use creds to create a client to interact with the Google Drive API
    scope = [
        'https://spreadsheets.google.com/feeds',
        'https://www.googleapis.com/auth/drive'
    ]
    # TODO put filename in config file
    creds = ServiceAccountCredentials.from_json_keyfile_name(
        token_filename,
        scope
    )
    client = gspread.authorize(creds)

    # Find a spreadsheet by name and open it.
    spreadsheet = client.open(sheet_name)
    print('data connected')
    return spreadsheet
