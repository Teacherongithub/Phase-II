"""
Alembic environment configuration for SQLModel
"""
import os
import sys
from logging.config import fileConfig
from pathlib import Path

from sqlalchemy import engine_from_config, pool
from alembic import context

# -------------------------------------------------------------------
# Fix Python path so "app" package can be imported
# -------------------------------------------------------------------
# Get the project root directory (E:\Phase II\backend)
# alembic.ini is in the project root, alembic/env.py is in alembic folder
BASE_DIR = Path(__file__).resolve().parent.parent  # Go up two levels from alembic/env.py

print(f"🔧 Project root: {BASE_DIR}")
print(f"🔧 Current directory: {os.getcwd()}")

# Add project root to Python path
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

# -------------------------------------------------------------------
# Load environment variables
# -------------------------------------------------------------------
try:
    from dotenv import load_dotenv
    dotenv_path = BASE_DIR / '.env'
    if dotenv_path.exists():
        load_dotenv(dotenv_path)
        print(f"✅ Loaded .env file from {dotenv_path}")
        
        # Check if DATABASE_URL is set
        if os.getenv("DATABASE_URL"):
            print(f"✅ DATABASE_URL is set")
        else:
            print(f"⚠ DATABASE_URL not found in .env")
    else:
        print(f"⚠ .env file not found at {dotenv_path}")
except ImportError:
    print("⚠ python-dotenv not installed")

# -------------------------------------------------------------------
# Import SQLModel
# -------------------------------------------------------------------
try:
    from sqlmodel import SQLModel
    print(f"✅ SQLModel imported")
except ImportError as e:
    print(f"❌ Failed to import SQLModel: {e}")
    raise

# -------------------------------------------------------------------
# Import ALL your models BEFORE setting target_metadata
# -------------------------------------------------------------------
print("\n🔄 Importing models...")

try:
    from app.models.task import Task
    print(f"✅ Imported Task model")
    print(f"   Table name: {Task.__tablename__}")
except ImportError as e:
    print(f"❌ Failed to import Task model: {e}")
    print(f"   sys.path: {sys.path}")
    raise

# Import other models as needed
# try:
#     from app.models.user import User
#     print(f"✅ Imported User model")
# except ImportError:
#     print("⚠ User model not found, skipping")

# -------------------------------------------------------------------
# Set up metadata for migrations
# -------------------------------------------------------------------
# Use SQLModel.metadata which now contains all imported models
target_metadata = SQLModel.metadata
print(f"\n✅ Using SQLModel.metadata for migrations")

# Show what tables are registered
if hasattr(target_metadata, 'tables') and target_metadata.tables:
    print(f"   Tables registered: {list(target_metadata.tables.keys())}")
else:
    print(f"   No tables registered yet")

# -------------------------------------------------------------------
# Alembic Config object
# -------------------------------------------------------------------
config = context.config

# Interpret the config file for Python logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# -------------------------------------------------------------------
# Get database URL from environment or config
# -------------------------------------------------------------------
def get_database_url():
    """Get database URL from environment or alembic.ini"""
    # First try environment variable
    database_url = os.getenv("DATABASE_URL")
    if database_url:
        # Mask password for logging
        if '@' in database_url:
            parts = database_url.split('@')
            if '://' in parts[0]:
                protocol_user = parts[0].split('://')
                if len(protocol_user) == 2:
                    protocol, userpass = protocol_user
                    if ':' in userpass:
                        user, _ = userpass.split(':', 1)
                        safe_url = f"{protocol}://{user}:****@{parts[1]}"
                        print(f"✅ Using DATABASE_URL from .env: {safe_url}")
                    else:
                        print(f"✅ Using DATABASE_URL from .env: {database_url}")
        return database_url
    
    # Try alembic.ini
    ini_url = config.get_main_option("sqlalchemy.url")
    if ini_url and ini_url != "postgresql://user:password@localhost/dbname":
        print(f"✅ Using database URL from alembic.ini: {ini_url[:50]}...")
        return ini_url
    
    print("❌ No valid database URL found!")
    print(f"   Checked DATABASE_URL: {'Found' if os.getenv('DATABASE_URL') else 'Not found'}")
    
    raise ValueError(
        "No database URL found. Please:\n"
        "1. Set DATABASE_URL in your .env file, OR\n"
        "2. Update sqlalchemy.url in alembic.ini\n\n"
        "Example .env entry:\n"
        "DATABASE_URL=postgresql://username:password@localhost:5432/yourdb"
    )

# -------------------------------------------------------------------
# Offline migrations
# -------------------------------------------------------------------
def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    print("\n⚡ Running migrations in OFFLINE mode")
    url = get_database_url()
    
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
        render_as_batch=True,
    )

    with context.begin_transaction():
        context.run_migrations()

# -------------------------------------------------------------------
# Online migrations
# -------------------------------------------------------------------
def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    print("\n⚡ Running migrations in ONLINE mode")
    
    # Get database URL
    database_url = get_database_url()
    
    # Update config with the URL
    config.set_main_option("sqlalchemy.url", database_url)
    
    print(f"🔗 Connecting to database...")
    
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        print(f"✅ Database connection successful")
        
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            render_as_batch=True,
        )

        with context.begin_transaction():
            print(f"📝 Applying migrations...")
            context.run_migrations()
            print(f"✅ Migrations completed successfully!")

# -------------------------------------------------------------------
# Run migrations based on mode
# -------------------------------------------------------------------
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()