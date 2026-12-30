import os
from dotenv import load_dotenv

load_dotenv()

print("OPENROUTER =", os.getenv("OPENROUTER_API_KEY"))
print("MYSQL_USER =", os.getenv("MYSQL_USER"))
print("MYSQL_PASSWORD =", os.getenv("MYSQL_PASSWORD"))
print("MYSQL_HOST =", os.getenv("MYSQL_HOST"))
print("MYSQL_DATABASE =", os.getenv("MYSQL_DATABASE"))