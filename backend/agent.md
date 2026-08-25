# VendorMart — Multi-Vendor E-Commerce Platform

VendorMart is a multi-vendor e-commerce platform where multiple vendors can manage their stores and products, customers can purchase products from different vendors, and administrators can manage and monitor the overall platform.

## User Roles

The system contains three primary user roles:

* Customer
* Vendor
* Admin

---

## 1. Customer Use Cases

Customers can perform the following actions:

* Register a new account
* Login and logout
* Manage profile information
* Browse available products
* Search products
* Filter and sort products
* Browse products by category
* View product details
* Add products to cart
* Remove products from cart
* Update product quantities in cart
* Add and manage shipping addresses
* Proceed to checkout
* Select a payment method
* Make payments
* Place orders
* View order history
* View order details
* Track order status
* Cancel an order when cancellation is allowed
* Receive order and payment notifications

---

## 2. Vendor Use Cases

Vendors can perform the following actions:

* Register a vendor account
* Login and logout
* Create a vendor/store profile
* Submit vendor account for admin approval
* View vendor approval status
* Manage store information
* Add new products
* Edit existing products
* Delete products
* Upload product images
* Assign products to categories
* Manage product prices
* Manage product inventory and stock
* Activate or deactivate products
* View customer orders related to their products
* Update order status
* View payment and transaction history
* View sales and revenue information
* View vendor dashboard analytics
* Receive new order notifications
* Receive vendor approval/rejection notifications

---

## 3. Admin Use Cases

Administrators can perform the following actions:

* Login and logout
* View admin dashboard
* View overall platform statistics
* Manage customers
* Manage vendors
* Approve vendor registrations
* Reject vendor registrations
* Block or deactivate vendors
* Monitor vendor stores
* Manage product categories
* Add categories
* Edit categories
* Delete categories
* Monitor all products
* Activate or deactivate products when required
* View all customer orders
* Monitor order statuses
* Monitor payments and transactions
* Manage platform notifications
* Deactivate users when required
* View platform sales and revenue
* View recent platform activity

---

## 4. Product and Category Use Cases

The product and category modules support the following functionality:

* Create product categories
* Update categories
* Delete categories
* Create products
* Update products
* Delete products
* Assign products to categories
* Upload product images
* Maintain product prices
* Maintain product stock
* Activate or deactivate products
* Search products
* Filter products
* Sort products
* Handle out-of-stock products

---

## 5. Cart and Order Use Cases

The cart and order modules support the following functionality:

* Create a shopping cart for a customer
* Add products to cart
* Remove products from cart
* Update product quantities
* Add products from multiple vendors to the same cart
* Calculate cart totals
* Proceed to checkout
* Create an order after checkout
* Store order items separately
* Identify the vendor associated with each order item
* Maintain shipping information
* Maintain payment status
* Maintain order status

### Order Statuses

The system may support the following order statuses:

* Pending
* Confirmed
* Processing
* Shipped
* Delivered
* Cancelled

---

## 6. Payment Use Cases

The payment module supports the following functionality:

* Initiate a payment
* Store payment information
* Link payments with orders
* Handle successful payments
* Handle failed payments
* Handle pending payments
* Display payment status to customers
* Maintain transaction history
* Calculate vendor earnings
* Allow administrators to monitor transactions

Possible payment methods can include:

* Cash on Delivery
* Stripe
* Other payment gateways

---

## 7. Notification Use Cases

The notification module can generate notifications for different system events.

### Customer Notifications

* Order placed successfully
* Payment successful or failed
* Order confirmed
* Order shipped
* Order delivered
* Order cancelled

### Vendor Notifications

* New order received
* Payment information
* Vendor account approved
* Vendor account rejected
* Product or order related updates

### Admin Notifications

* New vendor registration
* Important payment events
* Important order events
* Platform activity requiring administrator attention

---

## 8. Dashboard Use Cases

### Customer Dashboard

Customers can view:

* Profile information
* Recent orders
* Order history
* Order statuses
* Notifications

### Vendor Dashboard

Vendors can view:

* Total products
* Active products
* Out-of-stock products
* Total orders
* Pending orders
* Completed orders
* Sales
* Revenue
* Recent orders
* Notifications

### Admin Dashboard

Administrators can view:

* Total customers
* Total vendors
* Pending vendor approvals
* Total products
* Total categories
* Total orders
* Total payments
* Total sales/revenue
* Recent orders
* Recent users
* Recent vendor registrations
* Platform activity

---

## Basic Application Flow

```text
Customer
   ↓
Browse Products
   ↓
Add Products to Cart
   ↓
Checkout
   ↓
Payment
   ↓
Order Created
   ↓
Vendor Receives Order
   ↓
Vendor Processes Order
   ↓
Order Shipped
   ↓
Customer Receives Order


Vendor
   ↓
Register
   ↓
Admin Approval
   ↓
Create / Manage Store
   ↓
Add Products
   ↓
Manage Inventory
   ↓
Receive Orders
   ↓
Process Orders
   ↓
View Sales & Revenue


Admin
   ↓
Manage Customers
   ↓
Approve / Reject Vendors
   ↓
Manage Categories
   ↓
Monitor Products
   ↓
Monitor Orders
   ↓
Monitor Payments
   ↓
View Platform Analytics
```

## Core Modules

VendorMart will initially contain the following major modules:

* Authentication and User Management
* Vendor Management
* Category Management
* Product Management
* Cart Management
* Order Management
* Payment Management
* Notification Management
* Dashboard and Analytics
