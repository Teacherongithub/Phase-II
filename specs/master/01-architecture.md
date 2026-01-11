Directory Structure (Planned)
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                      # FastAPI application entry point
│   ├── config.py                    # Configuration management
│   ├── database.py                  # Database connection and session
│   ├── dependencies.py              # Dependency injection helpers
│   │
│   ├── models/                      # SQLModel database models
│   │   ├── __init__.py
│   │   ├── user.py                  # User model
│   │   └── task.py                  # Task model
│   │
│   ├── schemas/                     # Pydantic request/response schemas
│   │   ├── __init__.py
│   │   ├── user.py                  # User schemas
│   │   └── task.py                  # Task schemas
│   │
│   ├── routers/                     # API route handlers
│   │   ├── __init__.py
│   │   ├── auth.py                  # Authentication endpoints
│   │   └── tasks.py                 # Task CRUD endpoints
│   │
│   ├── services/                    # Business logic layer
│   │   ├── __init__.py
│   │   ├── auth_service.py          # Authentication logic
│   │   └── task_service.py          # Task operations
│   │
│   └── middleware/                  # Custom middleware
│       ├── __init__.py
│       └── auth_middleware.py       # JWT validation
│
├── alembic/                         # Database migrations
│   ├── versions/
│   │   └── 001_initial_schema.py
│   ├── env.py
│   └── alembic.ini
│
├── tests/                           # Test suite
│   ├── __init__.py
│   ├── conftest.py                  # Pytest fixtures
│   ├── test_auth.py                 # Authentication tests
│   └── test_tasks.py                # Task endpoint tests
│
├── CLAUDE.md                        # This file
├── .env                             # Environment variables (gitignored)
├── .env.example                     # Example environment variables
├── requirements.txt                 # Python dependencies
├── Dockerfile                       # Docker configuration (optional)
└── README.md                        # Setup instructions
