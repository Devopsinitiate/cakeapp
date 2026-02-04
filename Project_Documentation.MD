# Mena’s Cakes Web App (MVP)

## 1. Overview

This document outlines the requirements and technical plan for building a **Minimum Viable Product (MVP)** web application for **Mena’s Cakes**. The web app will allow customers to view available baked goods, place orders online, and automatically send order details to the business owner via **WhatsApp** for confirmation and delivery coordination.

The system will be built using:

* **Backend:** Python (Django)
* **Frontend:** HTML + TailwindCSS + Vanilla JavaScript
* **Order Communication:** WhatsApp (Click-to-Chat / API-ready structure)

---

## 2. Business Description

Mena’s Cakes currently specializes in:

* Cupcakes
* Foil cakes
* Large cakes
* Cake parfaits

Available flavors include:

* Red Velvet
* Vanilla
* Chocolate

The web app will digitize the ordering process while keeping confirmation and delivery personal through WhatsApp.

---

## 3. MVP Goals

The MVP focuses on simplicity and speed to market.

### Primary Goals

* Display cake products and variants clearly
* Allow customers to place orders online
* Send order details directly to the owner’s WhatsApp
* Collect basic customer delivery information

### Out of Scope (for MVP)

* Online payments
* User accounts/login
* Admin dashboards
* Inventory automation

---

## 4. Target Users

* **Customers:** Individuals ordering cakes for personal or event use
* **Business Owner (Admin):** Receives and confirms orders via WhatsApp

---

## 5. Core Features (MVP)

### 5.1 Product Catalog

* Product categories:

  * Cupcakes
  * Foil Cakes
  * Large Cakes
  * Cake Parfaits
* Each product includes:

  * Name
  * Category
  * Flavor options (Red Velvet, Vanilla, Chocolate)
  * Size (where applicable)
  * Price
  * Product image

---

### 5.2 Order Placement

Customers can:

* Select product(s)
* Choose flavor and size
* Specify quantity
* Add special instructions (e.g., writing on cake)

---

### 5.3 Customer Information

Order form collects:

* Full name
* Phone number
* Delivery address
* Preferred delivery date
* Additional notes

---

### 5.4 WhatsApp Order Submission

* On order submission:

  * Order details are formatted into a clear message
  * Customer is redirected to WhatsApp using a **Click-to-Chat** link
  * Message is pre-filled with order summary

Example WhatsApp Message:

```
Hello Mena’s Cakes 👋

New Order Details:
- Product: Large Cake
- Flavor: Red Velvet
- Size: 10 inches
- Quantity: 1

Customer Name: Jane Doe
Phone: 0700000000
Delivery Address: Westlands
Delivery Date: 12 Aug 2026

Special Instructions:
Happy Birthday John 🎉
```

---

## 6. Technical Architecture

### 6.1 Backend (Django)

#### Responsibilities

* Serve dynamic pages
* Store products and orders
* Handle order submission logic

#### Key Django Apps

* `products` – manage cakes and variants
* `orders` – handle customer orders
* `core` – homepage and static pages

---

### 6.2 Database Models (Simplified)

#### Product

* id
* name
* category
* description
* base_price
* image

#### Flavor

* id
* name (Red Velvet, Vanilla, Chocolate)

#### Order

* id
* customer_name
* phone_number
* address
* delivery_date
* notes
* created_at

#### OrderItem

* order
* product
* flavor
* quantity
* price

---

### 6.3 Frontend

#### Technologies

* **TailwindCSS** for styling
* **Vanilla JavaScript** for interactivity

#### Pages

* Home page (brand + highlights)
* Products listing page
* Product detail page
* Order form page
* Order success / redirect page

---

### 6.4 WhatsApp Integration

#### MVP Approach

* Use WhatsApp Click-to-Chat URL:

```
https://wa.me/<OWNER_PHONE>?text=<ENCODED_MESSAGE>
```

#### Notes

* No API key required
* Reliable and fast
* Easy upgrade to WhatsApp Business API later

---

## 7. User Flow (MVP)

1. User visits website
2. Browses available cakes
3. Selects product, flavor, size, quantity
4. Fills delivery details
5. Clicks **“Place Order”**
6. Redirected to WhatsApp with order summary
7. Owner confirms order and delivery via WhatsApp

---

## 8. UI/UX Guidelines

* Clean, minimal design
* Warm bakery-inspired colors
* Large product images
* Clear call-to-action buttons
* Mobile-first layout

TailwindCSS will be used to ensure:

* Responsive design
* Consistent spacing and typography

---

## 9. Security & Validation (MVP Level)

* Server-side form validation (Django Forms)
* Basic spam prevention (required fields)
* No sensitive payment data stored

---

## 10. Deployment (Suggested)

* **Backend:** Django on Render / Railway / DigitalOcean
* **Database:** PostgreSQL or SQLite (initial MVP)
* **Static Files:** Django + WhiteNoise
* **Domain:** Custom domain for Mena’s Cakes

---

## 11. Future Enhancements (Post-MVP)

* Online payments (M-Pesa / Stripe)
* Admin dashboard for order tracking
* Customer accounts
* Order history
* Inventory tracking
* Email notifications
* WhatsApp Business API integration

---

## 12. Success Criteria for MVP

* Customers can place orders without confusion
* Orders reach WhatsApp with correct details
* Reduced manual order errors
* Faster order confirmations

---

**Prepared for:** Mena’s Cakes
**Purpose:** MVP Web Application Development

Project Structure
menas_cakes/
├── menas_cakes/           # Main project directory
│   ├── __init__.py
│   ├── settings.py        # Settings configuration
│   ├── urls.py           # Main URL configuration
│   └── wsgi.py
├── core/                  # Core app (homepage)
│   ├── __init__.py
│   ├── views.py
│   └── urls.py
├── products/              # Products app
│   ├── __init__.py
│   ├── models.py         # Product & Flavor models
│   ├── views.py          # Product views
│   ├── urls.py
│   └── admin.py
├── orders/                # Orders app
│   ├── __init__.py
│   ├── models.py         # Order & OrderItem models
│   ├── views.py          # Order & cart views
│   ├── urls.py
│   ├── forms.py
│   └── admin.py
├── templates/             # HTML templates
│   ├── base.html
│   ├── core/
│   │   └── home.html
│   ├── products/
│   │   ├── product_list.html
│   │   └── product_detail.html
│   └── orders/
│       ├── create_order.html
│       └── order_whatsapp.html
├── static/               # Static files (CSS, JS, images)
├── media/                # User uploaded files
├── manage.py
└── requirements.txt