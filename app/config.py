from dotenv import load_dotenv
import os

load_dotenv()

APP_NAME = os.getenv("APP_NAME")
APP_VERSION = os.getenv("APP_VERSION")
APP_ENV = os.getenv("APP_ENV")
HOST = os.getenv("HOST")
PORT = os.getenv("PORT")

STORAGE_PATH = os.getenv("STORAGE_PATH")