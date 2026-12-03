# 🛒 E-Cart – Online Shopping Website

E-Cart is a Django-based online shopping web application that allows users to register, log in, browse products, add products to their shopping cart, manage quantities, and complete checkout to generate an order bill.

## 🚀 Features

### 👤 User Authentication
- User Registration
- User Login and Logout
- Personalized user experience

### 🛍️ Product Management
- Display available products
- View individual product details
- Product images and pricing
- Product categories

### 🛒 Shopping Cart
- Add products to cart
- Increase or decrease product quantities
- Automatically remove products when quantity reaches zero
- View cart items

### 📦 Order Management
- Checkout functionality
- Create orders and order items
- Calculate individual product amounts
- Calculate total order amount
- Generate order bill
- Clear cart after successful checkout

## 🛠️ Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Django
- **Database:** MySQL
- **Tools:** VS Code, MySQL Workbench, Git, GitHub

## 📂 Project Structure

```text
online_shopping/
│
├── accounts/
│
├── products/
│
├── cart/
│
├── orders/
│
├── online_shopping/
│   ├── settings.py
│   ├── urls.py
│
├── static/
│   └── css/
│
├── templates/
│
├── manage.py
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd online_shopping
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install django mysqlclient
```

Install any additional packages required by the project.

### 6. Configure MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE ecart;
```

Configure your database credentials in `settings.py`.

Do not upload your actual database password or secret key to GitHub.

### 7. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 🎯 Project Workflow

1. Register a new account.
2. Log in to the application.
3. Browse available products.
4. View product details.
5. Add products to the shopping cart.
6. Update product quantities.
7. Proceed to checkout.
8. Generate the order bill.

## 👩‍💻 Developer

**Archana Jaladi**

Computer Science and Engineering Graduate

Interested in Python Full Stack Development and building web applications.

## 📌 Future Enhancements

- Online payment integration
- Order history
- Product search and filtering
- User profile management
- Admin dashboard

---

⭐ If you find this project interesting, feel free to explore the repository!# 🛒 E-Cart – Online Shopping Website

E-Cart is a Django-based online shopping web application that allows users to register, log in, browse products, add products to their shopping cart, manage quantities, and complete checkout to generate an order bill.

## 🚀 Features

### 👤 User Authentication
- User Registration
- User Login and Logout
- Personalized user experience

### 🛍️ Product Management
- Display available products
- View individual product details
- Product images and pricing
- Product categories

### 🛒 Shopping Cart
- Add products to cart
- Increase or decrease product quantities
- Automatically remove products when quantity reaches zero
- View cart items

### 📦 Order Management
- Checkout functionality
- Create orders and order items
- Calculate individual product amounts
- Calculate total order amount
- Generate order bill
- Clear cart after successful checkout

## 🛠️ Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Django
- **Database:** MySQL
- **Tools:** VS Code, MySQL Workbench, Git, GitHub

## 📂 Project Structure

```text
online_shopping/
│
├── accounts/
│
├── products/
│
├── cart/
│
├── orders/
│
├── online_shopping/
│   ├── settings.py
│   ├── urls.py
│
├── static/
│   └── css/
│
├── templates/
│
├── manage.py
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd online_shopping
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install django mysqlclient
```

Install any additional packages required by the project.

### 6. Configure MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE ecart;
```

Configure your database credentials in `settings.py`.

Do not upload your actual database password or secret key to GitHub.

### 7. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 🎯 Project Workflow

1. Register a new account.
2. Log in to the application.
3. Browse available products.
4. View product details.
5. Add products to the shopping cart.
6. Update product quantities.
7. Proceed to checkout.
8. Generate the order bill.

## 👩‍💻 Developer

**Archana Jaladi**

Computer Science and Engineering Graduate

Interested in Python Full Stack Development and building web applications.

## 📌 Future Enhancements

- Online payment integration
- Order history
- Product search and filtering
- User profile management
- Admin dashboard

---

⭐ If you find this project interesting, feel free to explore the repository!
