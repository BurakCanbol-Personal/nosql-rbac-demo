# NoSQL RBAC Demo

A small Flask backend and UI for experimenting with role-based access control (RBAC) over document-style data.

This project was built as preparation for a thesis topic involving portable RBAC mechanisms for NoSQL cloud databases.

## Features

- Document-based data model
- User roles and departments
- RBAC-protected document reading
- RBAC-protected document editing
- Read/write permission checks
- JSON-based storage for NoSQL-style simulation
- Simple web UI for testing access control behavior

## Roles

| Role | Permissions |
|---|---|
| admin | Can read and write all documents |
| department_manager | Can read and write documents in their department |
| editor | Can read and write assigned documents |
| viewer | Can only read assigned documents |

## Tech Stack

- Python
- Flask
- HTML
- CSS
- JavaScript
- JSON storage

## API Endpoints

- `GET /documents/<id>` → Read document if user has access
- `PUT /documents/<id>` → Update document if user has write access
- `GET /ui` → Web UI for testing RBAC behavior

## Example Usage

### Read document

```bash
curl http://localhost:5000/documents/1 -H "User-Id: u3"
```

### Update document
```bash
curl -X PUT http://localhost:5000/documents/1 \
-H "Content-Type: application/json" \
-H "User-Id: u3" \
-d '{"content": "Updated HR policy content"}'
```

### Forbidden update example
```bash
curl -X PUT http://localhost:5000/documents/1 \
-H "Content-Type: application/json" \
-H "User-Id: u4" \
-d '{"content": "Should not work"}'
```

### Web UI

## Run the server:
```bash
python3 run.py
```

## Open:

http://localhost:5000/ui


## Screenshot

![alt text](<Screenshot 2026-05-01 210718.png>)


### Example Users

| User ID | Name    | Role               | Department |
| ------- | ------- | ------------------ | ---------- |
| u1      | Burak   | admin              | IT         |
| u2      | Bade    | department_manager | HR         |
| u3      | Doruk   | editor             | HR         |
| u4      | Arda    | viewer             | HR         |
| u5      | Tuna    | viewer             | IT         |


### Project Purpose

The goal is to understand how access control can be implemented over document-oriented data before comparing this approach with database-specific RBAC models such as Firestore security rules or other NoSQL systems.

### Author

Burak Canbol
GitHub: https://github.com/BurakCanbol-Personal