import sys

if len(sys.argv) == 5:
    name = sys.argv[1]
    url = sys.argv[2]
    username = sys.argv[3]
    password = sys.argv[4]
else:
    print("No parameters received. Using default values.")
    name = "google"
    url = "www.google.com"
    username = "Chitra@1011"
    password = "101106"

print("Name of website   :", name)
print("URL of website    :", url)
print("Username          :", username)
print("Password          :", password)
