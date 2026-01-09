# Database Schema
## Tables

### users
- id: string (primary key)
- email: string (unique)
- name: string
- created_at: timestamp

### tasks
- id: integer (primary key)
- user_id: string (foreign key -> users.id)
- title: string (not null, 1-200 chars)
- description: text (nullable)
- completed: boolean (default false)
- created_at: timestamp
- updated_at: timestamp

## Rules
- Use SQLModel for all database operations.
- Connection string must come from environment variable: DATABASE_URL.