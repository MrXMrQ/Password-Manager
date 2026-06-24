# Backend API Documentation

Base URL: configured via `PUBLIC_API_URL`  
All protected endpoints require a Bearer token in the `Authorization` header.

```
Authorization: Bearer <token>
```

---

## Endpoints

### Health Check

```
GET /health
```

Returns the current status of the backend and database. No authentication required.

**Response `200`**
```json
{
  "backend": "running",
  "database": "connected"
}
```

`database` is `"down"` if the database connection fails.

---

### Register

```
POST /register
```

Creates a new user account. The email is stored encrypted; a deterministic HMAC-SHA256 hash is used for lookups.

**Request body**
```json
{
  "email": "user@example.com",
  "password": "secret"
}
```

**Response `201`**
```json
{ "message": "Successfully created new user" }
```

**Response `409`** — email already registered
```json
{ "error": "User with this email already exists" }
```

**Response `500`** — unexpected database error
```json
{ "error": "An internal error occurred" }
```

---

### Login

```
POST /login
```

Authenticates a user and returns a JWT access token.

**Request body**
```json
{
  "email": "user@example.com",
  "password": "secret"
}
```

**Response `200`**
```json
{
  "message": "Successfully logged in!",
  "token": "<jwt>"
}
```

**Response `401`** — wrong credentials
```json
{ "error": "Invalid email or password" }
```

---

### Delete Account

```
DELETE /delete-user
```

Permanently deletes the authenticated user and all their stored passwords.

**Headers** — authentication required

**Response `200`**
```json
{ "message": "User and all associated data successfully deleted!" }
```

**Response `401`** — missing or invalid token
```json
{ "error": "Invalid token" }
```

**Response `404`** — user not found
```json
{ "error": "User not found" }
```

---

### Get Password List

```
GET /get-password-list
```

Returns all stored passwords for the authenticated user. All fields are decrypted before returning.

**Headers** — authentication required

**Response `200`**
```json
{
  "passwords": [
    {
      "id": 1,
      "username": "myuser",
      "password": "mypassword",
      "website": "example.com",
      "uuid": "<user-uuid>"
    }
  ]
}
```

`website` may be `null`.

---

### Add Password

```
POST /add-password
```

Stores a new password entry for the authenticated user. All fields are encrypted at rest.

**Headers** — authentication required

**Request body**
```json
{
  "username": "myuser",
  "password": "mypassword",
  "website": "example.com"
}
```

`website` is optional.

**Response `201`**
```json
{ "message": "Successfully created new password!" }
```

**Response `422`** — missing required field
```json
{ "error": "Username is required" }
```
```json
{ "error": "Password is required" }
```

---

### Bulk Import via CSV

```
POST /upload-csv
```

Imports multiple password entries at once. Duplicate entries (same username, password, and website) are silently skipped.

**Headers** — authentication required

**Request body**
```json
{
  "passwords": [
    { "username": "user1", "password": "pass1", "website": "site.com" },
    { "username": "user2", "password": "pass2", "website": null }
  ]
}
```

**Response `201`** — at least one entry added
```json
{
  "message": "CSV upload completed: 2 added, 1 duplicates",
  "added": 2,
  "duplicates": 1,
  "failed": 0,
  "total": 3,
  "errors": null
}
```

**Response `400`** — no entries were added (all duplicates or all failed)

**Response `422`** — `passwords` is missing or not an array
```json
{ "error": "passwords must be a non-empty array" }
```

---

### Remove Password

```
DELETE /remove-password
```

Deletes a single password entry. The entry must belong to the authenticated user.

**Headers** — authentication required

**Request body**
```json
{ "id": 1 }
```

**Response `200`**
```json
{ "message": "Successfully deleted password with ID 1" }
```

**Response `404`** — not found or belongs to a different user
```json
{ "error": "Password entry not found or unauthorized" }
```

**Response `422`** — missing id
```json
{ "error": "Password ID is required" }
```

---

### Edit Password

```
PATCH /edit-password
```

Updates one or more fields of an existing password entry. Only include the fields you want to change.

**Headers** — authentication required

**Request body**
```json
{
  "id": 1,
  "username": "newuser",
  "password": "newpassword",
  "website": "newsite.com"
}
```

All fields except `id` are optional. To clear `website`, pass `"website": null`.

**Response `200`**
```json
{ "message": "Password with ID 1 successfully updated!" }
```

**Response `404`** — not found or belongs to a different user
```json
{ "error": "Password entry not found or unauthorized" }
```

**Response `422`** — missing id
```json
{ "error": "Password ID is required" }
```