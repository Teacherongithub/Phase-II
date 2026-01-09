Phase II: Todo Full-Stack Web Application

1.  **Objective**: Transform the existing console application into a modern multi-user web application with persistent storage and JWT-based authentication.

2.  **Technology Stack**:
    *   **Frontend**: Next.js 16 (App Router), Tailwind CSS
    *   **Backend**: Python FastAPI
    *   **ORM**: SQLModel
    *   **Database**: Neon Serverless PostgreSQL
    *   **Auth**: Better Auth with JWT plugin

3.  **Core Requirements**:
    *   **User Isolation**: Users must only see and modify their own tasks.
    *   **Authentication**: Frontend handles login via Better Auth; Backend verifies requests via JWT and a shared BETTER_AUTH_SECRET.
    *   **Persistence**: All data stored in Neon PostgreSQL.

4.  **API Endpoints**:
    *   `GET /api/tasks` - List current user's tasks.
    *   `POST /api/tasks` - Create a new task.
    *   `GET /api/tasks/{id}` - Get specific task details.
    *   `PUT /api/tasks/{id}` - Update a task.
    *   `DELETE /api/tasks/{id}` - Delete a task.
    *   `PATCH /api/tasks/{id}/complete` - Toggle task completion status.

5.  **Shared Secret Logic**: The FastAPI backend must implement a middleware that extracts the Bearer token, verifies it using the BETTER_AUTH_SECRET, and attaches the user_id to the request context.