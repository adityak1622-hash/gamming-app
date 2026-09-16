# 1GO PLUS — Gaming App

A demo browser-based casino-style web app. Flask backend, Tailwind CSS frontend, in-memory
"database" (no real payment processing, no persistent storage — resets on every server restart).

## Features

- **Login / onboarding** (`auth_onboarding.html`) — enter any name to create/enter a session
- **Lobby** (`dashboard_lobby.html`) — hub linking to all games
- **4 games**, each with a bet + win/cashout flow:
  - Stack (`stack_game.html`)
  - Spin Win (`spin_win.html`)
  - Dice (`dice_game.html`)
  - Mines (`mines_game.html`)
- **Wallet** (`wallet_transactions.html`) — deposit, withdraw, transaction history
- **Profile** (`user_profile.html`)
- **Admin dashboard** (`admin_dashboard.html`) — approve/decline pending withdrawals & deposits,
  view stats and all users

## Tech stack

- **Backend:** Python 3, Flask
- **Frontend:** Static HTML + Tailwind CSS (via CDN) + vanilla JS, rendered through Jinja2
- **Data:** A single in-memory Python dict (`db` in `app.py`) — no database engine, nothing
  persists across restarts

## Project structure

```
app.py                    # All backend logic — routes, in-memory db, game/wallet/admin APIs
auth_onboarding.html      # Login screen
dashboard_lobby.html      # Main lobby
stack_game.html           # Stack game
spin_win.html             # Spin Win game
dice_game.html            # Dice game
mines_game.html           # Mines game
wallet_transactions.html  # Wallet + transaction history
user_profile.html         # Profile page
admin_dashboard.html      # Admin panel
```

## How it works

1. **Login** (`POST /login`) — you type any text. The server checks it:
   - contains "crypto" → logs you in as the demo high-roller account (`CRYPTOWARRIOR_88`)
   - contains "admin" → logs you in as the admin account
   - anything else → creates a fresh guest-style account with a starting balance of ₹1250
   
   Your username is stored in the Flask `session`. There is **no password check** — see
   [Known issues](#known-issues).

2. **Lobby / games** — each game page reads your balance from `session`. Placing a bet calls
   that game's `/api/game/<name>/bet` endpoint (deducts balance, logs a `game_entry`
   transaction); winning calls `/win` or `/cashout` (adds payout, updates `winnings` and
   `win_rate`, logs a `game_win` transaction).

3. **Wallet** — `/api/deposit` instantly credits your balance (simulating a UPI deposit).
   `/api/withdraw` immediately deducts your balance and creates a **pending approval** that
   an admin must act on.

4. **Admin** (`/admin`) — lists all pending deposits/withdrawals and lets the admin approve
   (finalizes it) or decline (refunds the user if it was a withdrawal) via
   `/api/admin/approve/<tx_id>` and `/api/admin/decline/<tx_id>`.

## Full route list

| Route | Method | Purpose |
|---|---|---|
| `/` | GET | Redirects to lobby or login |
| `/login` | GET, POST | Login screen / handles login |
| `/logout` | GET | Clears session |
| `/lobby` | GET | Main dashboard |
| `/game/stack`, `/game/spinwin`, `/game/dice`, `/game/mines` | GET | Game pages |
| `/wallet` | GET | Wallet + transaction history |
| `/profile` | GET | Profile page |
| `/admin` | GET | Admin dashboard |
| `/api/deposit` | POST | Deposit funds |
| `/api/withdraw` | POST | Request a withdrawal |
| `/api/admin/approve/<tx_id>` | POST | Approve a pending transaction |
| `/api/admin/decline/<tx_id>` | POST | Decline a pending transaction |
| `/api/game/<name>/bet` | POST | Place a bet on a game |
| `/api/game/<name>/win` or `/cashout` | POST | Record a win/cashout |

## Running locally

```bash
pip install flask
python app.py
```

Visit `http://localhost:5000`.

> **Note:** as currently structured, the app's HTML files sit in the repo root, but Flask's
> `render_template()` looks in a `templates/` folder by default — see Known issues below.

## Known issues

These were found reading through the current code and should be fixed before this goes any
further:

1. **App won't run as-is.** `render_template()` expects files in `templates/`, but the `.html`
   files are in the repo root — every route will raise `TemplateNotFound`. Either move the
   HTML files into a `templates/` folder, or set `Flask(__name__, template_folder=".")`.
2. **Anyone can log in as admin.** `/login` grants the `ADMIN` role just because the typed
   text contains the word "admin" — no password or real credential check exists.
3. **`/admin` has no access control.** Any visitor can open `/admin` directly and
   approve/decline transactions, regardless of role.
4. **Hardcoded secret key** in `app.py` — should be loaded from an environment variable.
5. **`debug=True`** in `app.run()` — must be off outside local development (exposes the
   Werkzeug debugger, which allows remote code execution).
6. **Duplicated logic** — the bet/win/cashout code is nearly identical across all four games
   and could be refactored into shared helper functions.
7. **No persistence** — all data lives in a single in-memory dict and is lost on restart;
   there's no real database.
8. **No CSRF protection** on any POST endpoint.

## Disclaimer

This is a learning/portfolio project simulating a real-money style wallet (UPI/crypto
deposits & withdrawals). It has no real payment integration. If it's ever adapted to handle
actual money, real-money online gaming is tightly regulated in India — that's worth checking
into separately from the code itself.
