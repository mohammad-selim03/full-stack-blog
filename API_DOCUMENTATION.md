# API Documentation

Complete API documentation for the Django Blog application.

## Base URL
```
http://127.0.0.1:8000/api/
```

## Authentication

The API uses session-based authentication. For most endpoints, authentication is optional for read operations but required for write operations.

### Login
Not implemented in current version. Use Django admin session or implement token authentication.

## Endpoints

### Blog Posts

#### List Posts
```http
GET /api/blog/posts/
```

**Query Parameters:**
- `category` (string): Filter by category slug
- `tag` (string): Filter by tag name
- `author` (string): Filter by author username
- `search` (string): Search in title, content, excerpt
- `ordering` (string): Order by field (e.g., `-created_at`, `views`)
- `page` (integer): Page number for pagination

**Response:**
```json
{
  "count": 10,
  "next": "http://127.0.0.1:8000/api/blog/posts/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Getting Started with Django",
      "slug": "getting-started-with-django",
      "author": {
        "id": 1,
        "username": "admin",
        "email": "admin@example.com",
        "full_name": "Admin User"
      },
      "category": {
        "id": 1,
        "name": "Programming",
        "slug": "programming"
      },
      "excerpt": "Learn the basics of Django...",
      "featured_image": "/media/posts/2024/01/01/image.jpg",
      "status": "published",
      "tags": ["django", "python"],
      "views": 150,
      "comments_count": 5,
      "created_at": "2024-01-01T10:00:00Z",
      "published_at": "2024-01-01T10:00:00Z"
    }
  ]
}
```

#### Get Post Detail
```http
GET /api/blog/posts/{slug}/
```

**Response:**
```json
{
  "id": 1,
  "title": "Getting Started with Django",
  "slug": "getting-started-with-django",
  "author": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com",
    "full_name": "Admin User"
  },
  "category": {
    "id": 1,
    "name": "Programming",
    "slug": "programming"
  },
  "content": "<p>Full post content here...</p>",
  "excerpt": "Learn the basics of Django...",
  "featured_image": "/media/posts/2024/01/01/image.jpg",
  "status": "published",
  "tags": ["django", "python"],
  "views": 151,
  "comments": [
    {
      "id": 1,
      "author": {
        "id": 2,
        "username": "user1"
      },
      "content": "Great post!",
      "created_at": "2024-01-02T10:00:00Z",
      "replies": []
    }
  ],
  "created_at": "2024-01-01T10:00:00Z",
  "updated_at": "2024-01-01T10:00:00Z",
  "published_at": "2024-01-01T10:00:00Z"
}
```

#### Create Post
```http
POST /api/blog/posts/
```

**Authentication Required:** Yes

**Request Body:**
```json
{
  "title": "New Blog Post",
  "slug": "new-blog-post",
  "category": 1,
  "content": "<p>Post content here...</p>",
  "excerpt": "Short description",
  "status": "draft",
  "tags": ["tag1", "tag2"]
}
```

**Response:** 201 Created

#### Update Post
```http
PUT /api/blog/posts/{slug}/
PATCH /api/blog/posts/{slug}/
```

**Authentication Required:** Yes (must be author)

**Request Body:** Same as create

**Response:** 200 OK

#### Delete Post
```http
DELETE /api/blog/posts/{slug}/
```

**Authentication Required:** Yes (must be author)

**Response:** 204 No Content

#### Add Comment to Post
```http
POST /api/blog/posts/{slug}/add_comment/
```

**Authentication Required:** Yes

**Request Body:**
```json
{
  "content": "This is a comment",
  "parent": null
}
```

**Response:** 201 Created

### Categories

#### List Categories
```http
GET /api/blog/categories/
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Programming",
    "slug": "programming",
    "description": "Programming guides and tips",
    "posts_count": 15,
    "created_at": "2024-01-01T10:00:00Z"
  }
]
```

#### Get Category Detail
```http
GET /api/blog/categories/{slug}/
```

#### Create Category
```http
POST /api/blog/categories/
```

**Authentication Required:** Yes

**Request Body:**
```json
{
  "name": "New Category",
  "description": "Category description"
}
```

### Comments

#### List Comments
```http
GET /api/blog/comments/
```

**Response:**
```json
[
  {
    "id": 1,
    "post": 1,
    "author": {
      "id": 2,
      "username": "user1"
    },
    "content": "Great post!",
    "parent": null,
    "is_approved": true,
    "created_at": "2024-01-02T10:00:00Z",
    "updated_at": "2024-01-02T10:00:00Z",
    "replies": []
  }
]
```

#### Create Comment
```http
POST /api/blog/comments/
```

**Authentication Required:** Yes

**Request Body:**
```json
{
  "post": 1,
  "content": "This is a comment",
  "parent": null
}
```

#### Update Comment
```http
PUT /api/blog/comments/{id}/
PATCH /api/blog/comments/{id}/
```

**Authentication Required:** Yes (must be author)

#### Delete Comment
```http
DELETE /api/blog/comments/{id}/
```

**Authentication Required:** Yes (must be author)

### Users

#### List Users
```http
GET /api/users/
```

**Response:**
```json
[
  {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com",
    "first_name": "Admin",
    "last_name": "User",
    "full_name": "Admin User",
    "bio": "Blog administrator",
    "avatar": "/media/avatars/admin.jpg",
    "website": "https://example.com",
    "location": "New York",
    "twitter": "https://twitter.com/admin",
    "github": "https://github.com/admin",
    "linkedin": "https://linkedin.com/in/admin",
    "posts_count": 10,
    "created_at": "2024-01-01T10:00:00Z"
  }
]
```

#### Get User Profile
```http
GET /api/users/{username}/
```

#### Register User
```http
POST /api/users/
```

**Request Body:**
```json
{
  "username": "newuser",
  "email": "newuser@example.com",
  "password": "securepassword123",
  "password_confirm": "securepassword123",
  "first_name": "New",
  "last_name": "User"
}
```

**Response:** 201 Created

#### Get Current User
```http
GET /api/users/me/
```

**Authentication Required:** Yes

#### Update Profile
```http
PUT /api/users/update_profile/
PATCH /api/users/update_profile/
```

**Authentication Required:** Yes

**Request Body:**
```json
{
  "first_name": "Updated",
  "last_name": "Name",
  "bio": "Updated bio",
  "website": "https://newwebsite.com"
}
```

## Error Responses

### 400 Bad Request
```json
{
  "field_name": ["Error message"]
}
```

### 401 Unauthorized
```json
{
  "detail": "Authentication credentials were not provided."
}
```

### 403 Forbidden
```json
{
  "detail": "You do not have permission to perform this action."
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```

## Rate Limiting

Currently not implemented. Consider adding rate limiting for production.

## Pagination

Default page size: 10 items

Query parameters:
- `page`: Page number
- `page_size`: Items per page (if enabled)

## Filtering Examples

### Filter posts by category
```
GET /api/blog/posts/?category=programming
```

### Search posts
```
GET /api/blog/posts/?search=django
```

### Order posts by views
```
GET /api/blog/posts/?ordering=-views
```

### Combine filters
```
GET /api/blog/posts/?category=programming&ordering=-created_at&search=tutorial
```

## CORS

CORS is configured to allow requests from:
- http://localhost:3000
- http://127.0.0.1:3000

Update `CORS_ALLOWED_ORIGINS` in settings for production.

## Content Types

All requests and responses use `application/json` content type.

For file uploads (images), use `multipart/form-data`.
