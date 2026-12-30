from dotenv import load_dotenv
import os


load_dotenv(
    ".env"
)


print("ENV FILE CHECK")


print(
    os.getenv("GROQ_API_KEY")
)