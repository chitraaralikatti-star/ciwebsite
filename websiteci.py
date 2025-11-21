# ...existing code...
import sys

if len(sys.argv) == 5:
    name = sys.argv[1]
    url = sys.argv[2]
    username = sys.argv[3]
    password = sys.argv[4]
else:
    name = "google"
    url = "www.google.com"
    username = "chitra@1011"
    password = "101106"

print("name of website is :", name)
print("url of website is :", url)
print("username of website is :", username)
print("password of website is :", password)
# ...existing code...