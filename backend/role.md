# VendorMart — MVP API Documentation

VendorMart is a multi-vendor e-commerce platform with three main roles:

* Customer
* Vendor
* Admin

This MVP contains approximately **36 API operations**.

## Base URL

```text
http://127.0.0.1:8000/api/
```

For production:

```text
https://your-domain.com/api/
```

## Authentication

JWT authentication will be used.

Recommended approach:

```text
Access Token  → HttpOnly Cookie
Refresh Token → HttpOnly Cookie
```

The frontend should send requests with credentials enabled.

---

# API Summary

| Module                       | API Count |
| ---------------------------- | --------: |
| Authentication               |         6 |
| Public Products & Categories |         4 |
| Customer                     |         8 |
| Vendor                       |         9 |
| Admin                        |         7 |
| Notifications                |         2 |
| **Total**                    |    **36** |

---

# 1. Authentication APIs

## 1.1 Customer Registration

**Method**

```http
POST /api/auth/customer/register/
```

**Access**

```text
Public
```

**Purpose**

Register a new customer account.

**Request Body**

```json
{
  "first_name": "Ali",
  "last_name": "Khan",
  "email": "ali@example.com",
  "password": "StrongPassword123"
}
```

**Successful Response**

```json
{
  "message": "Customer registered successfully"
}
```

**Status**

```text
201 Created
```

---

## 1.2 Vendor Registration

**Method**

```http
POST /api/auth/vendor/register/
```

**Access**

```text
Public
```

**Purpose**

Register a new vendor account.

Vendor remains pending until approved by Admin.

**Request Body**

```json
{
  "first_name": "Ahmed",
  "last_name": "Raza",
  "email": "vendor@example.com",
  "password": "StrongPassword123",
  "business_name": "Ahmed Store"
}
```

**Successful Response**

```json
{
  "message": "Vendor registered successfully",
  "approval_status": "PENDING"
}
```

**Status**

```text
201 Created
```

---

## 1.3 Login

**Method**

```http
POST /api/auth/login/
```

**Access**

```text
Public
```

**Purpose**

Login Customer, Vendor, or Admin.

**Request**

```json
{
  "email": "user@example.com",
  "password": "StrongPassword123"
}
```

**Response**

```json
{
  "message": "Login successful",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "role": "CUSTOMER"
  }
}
```

JWT cookies are set by the backend.

**Status**

```text
200 OK
```

---

## 1.4 Refresh Access Token

**Method**

```http
POST /api/auth/refresh/
```

**Access**

```text
Refresh token required
```

**Purpose**

Generate a new access token using the refresh token cookie.

**Response**

```json
{
  "message": "Access token refreshed"
}
```

**Status**

```text
200 OK
```

---

## 1.5 Logout

**Method**

```http
POST /api/auth/logout/
```

**Access**

```text
Authenticated
```

**Purpose**

Logout current user and remove authentication cookies.

**Response**

```json
{
  "message": "Logout successful"
}
```

**Status**

```text
200 OK
```

---

## 1.6 Current User Profile

**Method**

```http
GET /api/auth/me/
```

**Access**

```text
Authenticated
```

**Purpose**

Return current logged-in user information.

**Response**

```json
{
  "id": 1,
  "first_name": "Ali",
  "last_name": "Khan",
  "email": "ali@example.com",
  "role": "CUSTOMER"
}
```

**Status**

```text
200 OK
```

---

# 2. Public Product and Category APIs

## 2.1 Category List

```http
GET /api/categories/
```

**Access**

```text
Public
```

**Purpose**

Return all active categories.

**Response**

```json
[
  {
    "id": 1,
    "name": "Electronics"
  },
  {
    "id": 2,
    "name": "Fashion"
  }
]
```

---

## 2.2 Category Detail

```http
GET /api/categories/{id}/
```

Example:

```http
GET /api/categories/1/
```

**Access**

```text
Public
```

**Purpose**

Return details of a specific category.

---

## 2.3 Product List

```http
GET /api/products/
```

**Access**

```text
Public
```

**Purpose**

Return all active products.

Supports:

```text
Search
Category filter
Price filter
Sorting
```

Examples:

```http
GET /api/products/?search=laptop
GET /api/products/?category=electronics
GET /api/products/?min_price=1000&max_price=50000
GET /api/products/?sort=price
```

**Response**

```json
[
  {
    "id": 10,
    "name": "Laptop",
    "price": "120000.00",
    "stock": 15,
    "image": "https://cloudinary.com/example.jpg"
  }
]
```

---

## 2.4 Product Detail

```http
GET /api/products/{id}/
```

Example:

```http
GET /api/products/10/
```

**Access**

```text
Public
```

**Purpose**

Return complete information about a single product.

---

# 3. Customer APIs

# Cart APIs

## 3.1 View Cart

```http
GET /api/cart/
```

**Access**

```text
Customer
```

**Purpose**

Return current customer's cart.

---

## 3.2 Add Product to Cart

```http
POST /api/cart/items/
```

**Request**

```json
{
  "product_id": 10,
  "quantity": 2
}
```

**Response**

```json
{
  "message": "Product added to cart"
}
```

---

## 3.3 Update Cart Quantity

```http
PATCH /api/cart/items/{id}/
```

**Request**

```json
{
  "quantity": 3
}
```

---

## 3.4 Remove Cart Item

```http
DELETE /api/cart/items/{id}/
```

**Response**

```json
{
  "message": "Item removed from cart"
}
```

---

# Order APIs

## 3.5 Place Order

```http
POST /api/orders/
```

**Access**

```text
Customer
```

**Purpose**

Create an order from customer's cart.

**Request**

```json
{
  "shipping_address": {
    "full_name": "Ali Khan",
    "phone": "03001234567",
    "address": "Lahore, Pakistan"
  },
  "payment_method": "COD"
}
```

**Response**

```json
{
  "message": "Order placed successfully",
  "order_id": 1001,
  "status": "PENDING"
}
```

---

## 3.6 Customer Order List

```http
GET /api/orders/
```

**Access**

```text
Customer
```

**Purpose**

Return logged-in customer's order history.

---

## 3.7 Customer Order Detail

```http
GET /api/orders/{id}/
```

Example:

```http
GET /api/orders/1001/
```

**Purpose**

Return details of one customer order.

---

## 3.8 Cancel Order

```http
POST /api/orders/{id}/cancel/
```

**Access**

```text
Customer
```

**Condition**

Order can only be cancelled when business rules allow it.

Example:

```text
PENDING    → Cancel allowed
CONFIRMED  → Possibly allowed
SHIPPED    → Cancel not allowed
DELIVERED  → Cancel not allowed
```

**Response**

```json
{
  "message": "Order cancelled successfully"
}
```

---

# 4. Vendor APIs

# Vendor Profile and Store

## 4.1 Vendor Profile / Store

```http
GET /api/vendor/profile/
```

**Access**

```text
Vendor
```

**Response**

```json
{
  "id": 5,
  "business_name": "Ahmed Store",
  "approval_status": "APPROVED",
  "store_logo": "https://cloudinary.com/logo.jpg",
  "store_banner": "https://cloudinary.com/banner.jpg"
}
```

---

## 4.2 Update Vendor Profile / Store

```http
PATCH /api/vendor/profile/
```

**Access**

```text
Vendor
```

Possible fields:

```json
{
  "business_name": "Ahmed Electronics",
  "business_phone": "03001234567",
  "business_address": "Lahore"
}
```

Vendor store images can be uploaded to Cloudinary.

---

# Vendor Product APIs

## 4.3 Vendor Product List

```http
GET /api/vendor/products/
```

**Access**

```text
Vendor
```

**Purpose**

Return only products belonging to the logged-in vendor.

---

## 4.4 Create Product

```http
POST /api/vendor/products/
```

**Request**

```json
{
  "name": "Wireless Headphones",
  "description": "Bluetooth wireless headphones",
  "category_id": 1,
  "price": 5000,
  "stock": 20,
  "image": "Cloudinary image URL"
}
```

**Response**

```json
{
  "message": "Product created successfully"
}
```

---

## 4.5 Vendor Product Detail

```http
GET /api/vendor/products/{id}/
```

**Access**

```text
Vendor
```

Vendor can only access their own product.

---

## 4.6 Update Product

```http
PATCH /api/vendor/products/{id}/
```

Example:

```json
{
  "price": 4500,
  "stock": 15
}
```

---

## 4.7 Delete Product

```http
DELETE /api/vendor/products/{id}/
```

**Response**

```json
{
  "message": "Product deleted successfully"
}
```

---

# Vendor Order APIs

## 4.8 Vendor Orders

```http
GET /api/vendor/orders/
```

**Purpose**

Return order items belonging to products owned by the vendor.

---

## 4.9 Update Vendor Order Status

```http
PATCH /api/vendor/orders/{id}/status/
```

**Request**

```json
{
  "status": "PROCESSING"
}
```

Possible statuses:

```text
PENDING
CONFIRMED
PROCESSING
SHIPPED
DELIVERED
CANCELLED
```

---

# 5. Admin APIs

# Admin Dashboard

## 5.1 Admin Dashboard

```http
GET /api/admin/dashboard/
```

**Access**

```text
Admin only
```

**Response**

```json
{
  "total_customers": 250,
  "total_vendors": 35,
  "pending_vendors": 4,
  "total_products": 620,
  "total_orders": 380,
  "total_revenue": 850000
}
```

---

# Vendor Management

## 5.2 Admin Vendor List

```http
GET /api/admin/vendors/
```

**Purpose**

Return all vendor accounts.

Supports filters:

```http
GET /api/admin/vendors/?status=PENDING
GET /api/admin/vendors/?status=APPROVED
```

---

## 5.3 Admin Vendor Detail

```http
GET /api/admin/vendors/{id}/
```

**Purpose**

Return detailed vendor information.

---

## 5.4 Approve or Reject Vendor

```http
PATCH /api/admin/vendors/{id}/status/
```

Approve:

```json
{
  "status": "APPROVED"
}
```

Reject:

```json
{
  "status": "REJECTED"
}
```

Possible statuses:

```text
PENDING
APPROVED
REJECTED
SUSPENDED
```

---

# Category Management

## 5.5 Admin Category List / Create

### List Categories

```http
GET /api/admin/categories/
```

### Create Category

```http
POST /api/admin/categories/
```

**Request**

```json
{
  "name": "Electronics",
  "description": "Electronic products"
}
```

---

## 5.6 Update Category

```http
PATCH /api/admin/categories/{id}/
```

**Request**

```json
{
  "name": "Consumer Electronics"
}
```

---

## 5.7 Admin User Management

```http
GET /api/admin/users/
```

**Purpose**

Allow Admin to view platform users.

Optional query:

```http
GET /api/admin/users/?role=CUSTOMER
GET /api/admin/users/?role=VENDOR
```

Admin can later be allowed to activate or deactivate users using the same resource if required.

---

# 6. Notification APIs

## 6.1 Notification List

```http
GET /api/notifications/
```

**Access**

```text
Authenticated
```

**Purpose**

Return notifications belonging to the logged-in user.

Example Customer notification:

```json
{
  "id": 1,
  "title": "Order Shipped",
  "message": "Your order #1001 has been shipped.",
  "is_read": false
}
```

Example Vendor notification:

```json
{
  "id": 2,
  "title": "New Order",
  "message": "You received a new order.",
  "is_read": false
}
```

---

## 6.2 Mark Notification as Read

```http
PATCH /api/notifications/{id}/read/
```

**Response**

```json
{
  "message": "Notification marked as read"
}
```

---



# Main Order Flow

```text
Customer
   ↓
Browse Products
   ↓
Add Product to Cart
   ↓
Place Order
   ↓
Order Status = PENDING
   ↓
Vendor receives order notification
   ↓
Vendor CONFIRMS order
   ↓
PROCESSING
   ↓
SHIPPED
   ↓
DELIVERED
```

---

# Vendor Registration Flow

```text
Vendor Signup
    ↓
Vendor Account Created
    ↓
Status = PENDING
    ↓
Admin Dashboard
    ↓
Admin Reviews Vendor
    ↓
Approve / Reject
    ↓
If APPROVED
    ↓
Vendor can manage products and orders
```

---

# Product Image Flow

VendorMart uses **Cloudinary** for product and store images.

```text
Vendor
   ↓
Upload Product Image
   ↓
Cloudinary
   ↓
Cloudinary returns URL
   ↓
URL stored in PostgreSQL
```

Example database value:

```text
https://res.cloudinary.com/.../product-image.jpg
```

---

# Payment Strategy for MVP

To keep the MVP simple, the initial payment method will be:

```text
Cash on Delivery (COD)
```

Order fields can contain:

```text
payment_method = COD
payment_status = PENDING
```

After delivery:

```text
payment_status = PAID
```

This avoids payment gateway complexity in the first version.

---

# Common HTTP Status Codes

| Status Code | Meaning                       |
| ----------- | ----------------------------- |
| `200`       | Request successful            |
| `201`       | Resource created              |
| `204`       | Resource deleted              |
| `400`       | Invalid request               |
| `401`       | User not authenticated        |
| `403`       | User does not have permission |
| `404`       | Resource not found            |
| `409`       | Conflict                      |
| `500`       | Server error                  |

---

# Suggested Backend App Mapping

```text
backend/
│
├── accounts/
│   └── Authentication APIs
│
├── vendors/
│   └── Vendor profile/store APIs
│
├── categories/
│   └── Category APIs
│
├── products/
│   └── Product APIs
│
├── cart/
│   └── Cart APIs
│
├── orders/
│   └── Order APIs
│
├── payments/
│   └── Reserved for future payment gateway
│
├── notifications/
│   └── Notification APIs
│
├── dashboard/
│   └── Admin dashboard APIs
│
└── config/
```

---

# Final MVP Scope

```text
Authentication
     6 APIs

Products & Categories
     4 APIs

Customer
     8 APIs

Vendor
     9 APIs

Admin
     7 APIs

Notifications
     2 APIs

----------------
TOTAL
     36 API Operations
```

This scope is suitable for the first VendorMart version because it demonstrates complete **Customer → Vendor → Admin** interaction without adding unnecessary features such as coupons, reviews, refunds, vendor payouts, advanced analytics, multiple payment gateways, or document verification.
