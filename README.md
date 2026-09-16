# 🎮 Gamming App

A browser-based gaming platform built as a **Python + Flask web project** with multiple interactive games, a wallet system, user profiles, authentication/onboarding, and an admin dashboard.

> **Project type:** Learning / portfolio project  
> **Backend:** Python + Flask  
> **Frontend:** HTML, Tailwind CSS, JavaScript  
> **Storage:** In-memory data for the current version

## ✨ Features

### 🎯 Multiple Games

The application currently includes four browser games:

- **Stack Game** — `stack_game.html`
- **Spin Win** — `spin_win.html`
- **Dice Game** — `dice_game.html`
- **Mines Game** — `mines_game.html`

Each game is connected to the Flask backend for handling game actions, balances, bets, wins, and cashouts.

### 👤 User System

- User onboarding / login flow
- Session-based user state
- User profile page
- Logout support

### 💰 Wallet & Transactions

- Deposit simulation
- Withdrawal requests
- Wallet balance tracking
- Transaction history
- Pending transaction handling

### 🛠️ Admin Dashboard

The admin section provides a central place to:

- View users
- View application statistics
- Review pending wallet transactions
- Approve or decline transactions

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| **Python 3** | Backend programming |
| **Flask** | Web framework and API routes |
| **HTML5** | Page structure |
| **Tailwind CSS** | UI styling |
| **JavaScript** | Client-side interaction |
| **Jinja2** | Server-side HTML rendering |
| **Python in-memory data** | Temporary application storage |

## 📂 Project Structure

```text
Gamming-App/
│
├── app.py                    # Flask backend, routes, APIs and application logic
│
├── auth_onboarding.html      # Login / onboarding page
├── dashboard_lobby.html      # Main gaming lobby
│
├── stack_game.html           # Stack game
├── spin_win.html             # Spin Win game
├── dice_game.html            # Dice game
├── mines_game.html           # Mines game
│
├── wallet_transactions.html  # Wallet and transaction history
├── user_profile.html         # User profile page
├── admin_dashboard.html      # Admin dashboard
│
└── README.md                 # Project documentation
```

## 🔄 Application Flow

```text
User
  ↓
Login / Onboarding
  ↓
Gaming Lobby
  ├── Stack
  ├── Spin Win
  ├── Dice
  └── Mines
  ↓
Wallet / Transactions
  ↓
User Profile

Admin
  ↓
Admin Dashboard
  ↓
Manage Users & Pending Transactions
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/adityak1622-hash/gamming-app.git
cd gamming-app
```

### 2. Install Flask

```bash
pip install flask
```

### 3. Start the application

```bash
python app.py
```

### 4. Open it in your browser

```text
http://localhost:5000
```

## 📌 Important Project Notes

The current version is designed for **learning and demonstration purposes**.

The application uses temporary in-memory data, so information such as users, balances, and transactions is not designed to survive a server restart.

For a production-ready application, the project would need a persistent database, secure authentication and authorization, environment-based secrets, CSRF protection, validation, logging, and other security controls.

The HTML pages are currently kept in the repository root. When using Flask's standard template loading behavior, they may need to be moved into a `templates/` directory or the Flask template configuration should be adjusted.

## 📚 What This Project Demonstrates

This project is useful for practicing:

- Flask routing
- GET and POST requests
- REST-style API endpoints
- Sessions
- Jinja2 templates
- Frontend/backend communication
- JavaScript event handling
- Wallet and transaction logic
- Game-state management
- Admin dashboard design
- Basic web application architecture

## 🔮 Possible Future Improvements

Some useful next steps for the project are:

- Add a proper database such as SQLite or PostgreSQL
- Improve authentication with password hashing and secure sessions
- Add proper role-based access control
- Add reusable game/service modules
- Add input validation and error handling
- Add automated tests
- Add responsive UI improvements
- Add deployment configuration

## ⚠️ Disclaimer

This repository is a **demo / educational gaming project**. It does not provide real payment processing or real-money gaming functionality. Any future implementation involving real money would require appropriate security, compliance, and legal review.

## 👨‍💻 Author

**Aditya Kumar**

GitHub: [@adityak1622-hash](https://github.com/adityak1622-hash)

---

⭐ Feel free to explore the code, experiment with the games, and use the project as a learning reference.