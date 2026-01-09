# REST API Endpoints

## Authentication
All endpoints require a valid JWT token in the header:
`Authorization: Bearer <token>`

## Endpoints

### GET /api/tasks
- **Description**: List all tasks for the logged-in user.
- **Response**: Array of Task objects.

### POST /api/tasks
- **Description**: Create a new task.
- **Body**: `{ "title": "string", "description": "string" }`

### PUT /api/tasks/{id}
- **Description**: Update an existing task.

### DELETE /api/tasks/{id}
- **Description**: Remove a task.

### PATCH /api/tasks/{id}/complete
- **Description**: Toggle the "completed" status.