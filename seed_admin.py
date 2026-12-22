from getpass import getpass
from auth import create_user

create_user(input("Username admin: "), getpass("Password: "), role="admin")
print("Admin dibuat")