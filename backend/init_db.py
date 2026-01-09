import os
from sqlmodel import SQLModel, create_engine
from app.models import User, Task  # This imports your table definitions
from dotenv import load_dotenv

load_dotenv()

# Neon connection string from your .env
DATABASE_URL = os.getenv("DATABASE_URL")

# Create the engine
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    print("🚀 Connecting to Neon and creating tables...")
    SQLModel.metadata.create_all(engine)
    print("✅ Success: Database initialized!")

if __name__ == "__main__":
    create_db_and_tables()