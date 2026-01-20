import sys
import json
from google.oauth2 import service_account
from google.auth.transport.requests import Request

def get_token(key_file, admin_email, scopes):
    creds = service_account.Credentials.from_service_account_file(
        key_file, scopes=scopes)
    delegated_creds = creds.with_subject(admin_email)
    delegated_creds.refresh(Request())
    return delegated_creds.token

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: get_token.py <key_file> <admin_email> <scope1,scope2,...>")
        sys.exit(1)
    
    key_file = sys.argv[1]
    admin_email = sys.argv[2]
    scopes = sys.argv[3].split(',')
    
    try:
        token = get_token(key_file, admin_email, scopes)
        print(token)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
