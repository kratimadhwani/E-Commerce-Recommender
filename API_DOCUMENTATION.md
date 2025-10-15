# API Documentation

## Base URL
```
http://localhost:5000/api
```

## Authentication
Currently, the API does not require authentication for demo purposes. In production, implement proper authentication.

## Endpoints

### Health Check
- **GET** `/health`
- **Description**: Check if the API is running
- **Response**: 
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T00:00:00.000Z"
}
```

### Products

#### Get All Products
- **GET** `/products`
- **Query Parameters**:
  - `page` (optional): Page number (default: 1)
  - `per_page` (optional): Items per page (default: 20)
  - `category` (optional): Filter by category
- **Response**:
```json
{
  "products": [
    {
      "id": 1,
      "name": "Wireless Bluetooth Headphones",
      "description": "High-quality wireless headphones...",
      "price": 199.99,
      "category": "Electronics",
      "brand": "TechSound",
      "image_url": "https://example.com/image.jpg",
      "features": {
        "wireless": true,
        "noise_cancellation": true,
        "battery_life": "30 hours"
      },
      "created_at": "2024-01-01T00:00:00.000Z",
      "updated_at": "2024-01-01T00:00:00.000Z"
    }
  ],
  "total": 100,
  "pages": 5,
  "current_page": 1
}
```

#### Get Product by ID
- **GET** `/products/{id}`
- **Response**: Single product object (same structure as above)

#### Create Product
- **POST** `/products`
- **Body**:
```json
{
  "name": "Product Name",
  "description": "Product description",
  "price": 99.99,
  "category": "Electronics",
  "brand": "Brand Name",
  "image_url": "https://example.com/image.jpg",
  "features": {
    "key": "value"
  }
}
```

### Users

#### Create User
- **POST** `/users`
- **Body**:
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "preferences": {
    "categories": ["Electronics", "Sports"],
    "price_range": [50, 200]
  }
}
```

#### Get User
- **GET** `/users/{id}`
- **Response**:
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "preferences": {
    "categories": ["Electronics", "Sports"],
    "price_range": [50, 200]
  },
  "created_at": "2024-01-01T00:00:00.000Z",
  "updated_at": "2024-01-01T00:00:00.000Z"
}
```

### Interactions

#### Record Interaction
- **POST** `/interactions`
- **Body**:
```json
{
  "user_id": 1,
  "product_id": 1,
  "interaction_type": "view",
  "rating": 4.5
}
```
- **Interaction Types**: `view`, `like`, `purchase`, `rating`

#### Get User Interactions
- **GET** `/interactions/{user_id}`
- **Response**:
```json
[
  {
    "id": 1,
    "user_id": 1,
    "product_id": 1,
    "interaction_type": "view",
    "rating": 4.5,
    "timestamp": "2024-01-01T00:00:00.000Z"
  }
]
```

### Recommendations

#### Get Recommendations
- **GET** `/recommendations/{user_id}`
- **Query Parameters**:
  - `limit` (optional): Number of recommendations (default: 10)
- **Response**:
```json
{
  "user_id": 1,
  "recommendations": [
    {
      "product_id": 1,
      "product": {
        "id": 1,
        "name": "Wireless Bluetooth Headphones",
        "description": "High-quality wireless headphones...",
        "price": 199.99,
        "category": "Electronics",
        "brand": "TechSound",
        "image_url": "https://example.com/image.jpg",
        "features": {
          "wireless": true,
          "noise_cancellation": true,
          "battery_life": "30 hours"
        }
      },
      "score": 0.85,
      "methods": ["collaborative", "content_based"],
      "reason": "Recommended based on: collaborative, content_based"
    }
  ],
  "timestamp": "2024-01-01T00:00:00.000Z"
}
```

#### Get Detailed Recommendations with Explanations
- **GET** `/recommendations/{user_id}/detailed`
- **Query Parameters**:
  - `limit` (optional): Number of recommendations (default: 5)
- **Response**: Same as above but includes `explanation` field with LLM-generated text

#### Explain Recommendation
- **POST** `/recommendations/explain`
- **Body**:
```json
{
  "user_id": 1,
  "product_id": 1,
  "reason": "Recommended based on: collaborative, content_based"
}
```
- **Response**:
```json
{
  "explanation": "Based on your shopping history, we think you'll love these wireless headphones because they match your preferences in the Electronics category and similar users have enjoyed this product.",
  "user_id": 1,
  "product_id": 1
}
```

## Error Responses

All endpoints may return error responses in the following format:

```json
{
  "error": "Error message description"
}
```

Common HTTP status codes:
- `200`: Success
- `201`: Created
- `400`: Bad Request
- `404`: Not Found
- `500`: Internal Server Error

## Rate Limiting

Currently no rate limiting is implemented. In production, implement appropriate rate limiting.

## CORS

The API supports CORS for frontend integration. All origins are allowed in development mode.
