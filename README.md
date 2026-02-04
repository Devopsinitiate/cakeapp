# Mena's Cakes MVP 🍰

A modern, mobile-responsive web application designed for **Mena's Cakes** to streamline customer ordering and order management.

## 🚀 Key Features

### For Customers
- **Interactive Menu**: Browse cakes and treats with high-quality images.
- **Customizable Orders**: Select flavors, sizes, and quantities.
- **WhatsApp Integration**: Orders are automatically formatted and sent to the business owner via WhatsApp for instant confirmation.
- **Mobile-First Design**: Seamless ordering experience on any device.

### For Admin (Business Owner)
- **Comprehensive Dashboard**: View quick statistics on orders and products.
- **Product Management**: Easily add, edit, or remove products and flavors.
- **Order Tracking**: Manage customer orders with status updates and detailed information.
- **Quick Contact**: Reach out to customers directly via WhatsApp from the dashboard.

## 🛠 Tech Stack
- **Backend**: Django (Python)
- **Frontend**: Tailwind CSS, Vanilla JS
- **Database**: SQLite (Development) / PostgreSQL (Production ready)
- **Integration**: WhatsApp Click-to-Chat API

## 📋 Setup & Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Devopsinitiate/cakeapp.git
   cd cakeapp
   ```

2. **Set up Environment**:
   Create a `.env` file in the root directory:
   ```env
   SECRET_KEY='your-secret-key'
   DEBUG=True
   WHATSAPP_BUSINESS_NUMBER='2348024556963'
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Migrations & Start Server**:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

---

*Handcrafted with ❤️ for **Mena's Cakes***
*Signed,*
**Antigravity AI Developer**
