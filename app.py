import os
import uuid
from datetime import datetime
# pyrefly: ignore [missing-import]
from flask import Flask, render_template, request, redirect, url_for, session, jsonify

app = Flask(__name__)
app.secret_key = "super_secret_gaming_key_1go_plus"

# In-memory "database" to share state across requests
db = {
    "users": {
        "guest": {
            "username": "guest_user",
            "balance": 1250.00,
            "winnings": 0.00,
            "bets": 0,
            "win_rate": 0.0,
            "verified": False,
            "role": "USER",
            "avatar": "https://lh3.googleusercontent.com/aida-public/AB6AXuC-yz2giWCDdAxwoghUCeaVaU42-rT2xxvo9BbHeU6wf6s1xzb9M_WolREXaPK3z2iYmYuSO8l7hWznjpLlVNYdedG75_PjkXdiXjn0-1t0xifcjxfQ51FaeI9wvelgK5jrDUxAsNLT2Y2dBr1rWR3QdRf7miKSY2aFpI-c3XR9u-1C7XGpTy5tM2jOhf65gBCHxgjvvf1IUaN4KWO-x5hpPIWtB0Fv-BunRvpY47YPkqldRTvv_D9qeIIYCUkrOgIaAKY9-x8MQ_3b"
        },
        "cryptowarrior_88": {
            "username": "CRYPTOWARRIOR_88",
            "balance": 1250.00,
            "winnings": 42850.50,
            "bets": 1482,
            "win_rate": 64.2,
            "verified": True,
            "role": "USER",
            "avatar": "https://lh3.googleusercontent.com/aida-public/AB6AXuDQTDDNzUPRP7a6DFnykeJ6sxpjg3Emh2UE5Os8z3e2k3GpdzemnMxeU5zvMEvQ91OWgeF0UXO7OwhbHSa07CYAaqIoQoCNI3c-a8dt5sAxiUcqWOsPFrGWfq0SQOk6UvVg-gDUs--c__S7EqnDM5xxHNymBN_gQAwvID0rG5M1AelljhoOpwg_3BrY5NULPtXh7jslT7VBXSjTlQZwhkUlzPjMNnaEv2vjlLRkE01_-ikQbfG-BGgX_bKRbv9At8y1OXgO4UMIRJu5"
        },
        "admin": {
            "username": "admin_chief",
            "balance": 100000.00,
            "winnings": 0.00,
            "bets": 0,
            "win_rate": 100.0,
            "verified": True,
            "role": "ADMIN",
            "avatar": "https://lh3.googleusercontent.com/aida-public/AB6AXuBb0p5jXlt4OkKqBS8aO6nClDOzAk57W-uL5Bw38y7JU-bDYRvmvq3--D-7tQ86E5AXeg8DamXwHbrkGPO3p8Mrz5DibMwqCQqGbMzLHerQDhFDlRXoLyrzZIlWNSswd6jF94SLW5cNL8L-lYObvkXb8rAWGkM7AQf72_YQyIbSzQ1fvahCdvt9sZiM3CM9-BCTJ86vOevRoIjNXPF1iyEayhOq51zVyhTRGWD1zxOoCYc7bG7xFXAbRff0LSmZAbm-3zdOeMuSeRtL"
        }
    },
    "transactions": [
        {
            "id": "tx_initial_1",
            "username": "CRYPTOWARRIOR_88",
            "title": "Deposit via UPI",
            "amount": 500.00,
            "type": "deposit",
            "status": "Completed",
            "time": "Today, 02:45 PM"
        },
        {
            "id": "tx_initial_2",
            "username": "CRYPTOWARRIOR_88",
            "title": "Entry: Pro League S2",
            "amount": -250.00,
            "type": "game_entry",
            "status": "Completed",
            "time": "Yesterday, 10:15 PM"
        }
    ],
    "pending_approvals": [
        {
            "id": "tx_pending_1",
            "username": "CRYPTOWARRIOR_88",
            "amount": 1000.00,
            "type": "WITHDRAWAL",
            "method": "UPI (Internal Wallet)",
            "status": "Pending",
            "time": "Today, 04:30 PM"
        },
        {
            "id": "tx_pending_2",
            "username": "j.doe_crypto",
            "amount": 1500.00,
            "type": "WITHDRAWAL",
            "method": "USDT (TRC-20) - TXID: ...7a2b9",
            "status": "Pending",
            "time": "Today, 02:45 PM"
        },
        {
            "id": "tx_pending_3",
            "username": "lunar_xray",
            "amount": 5000.00,
            "type": "DEPOSIT",
            "method": "Bank Transfer - Verification Pending",
            "status": "Pending",
            "time": "Yesterday, 10:15 PM"
        },
        {
            "id": "tx_pending_4",
            "username": "cyber_junkie",
            "amount": 240.00,
            "type": "WITHDRAWAL",
            "method": "BTC - Internal Wallet",
            "status": "Pending",
            "time": "12 Oct, 05:30 PM"
        }
    ],
    "admin_stats": {
        "revenue_24h": 482904.22,
        "active_players": 14208,
        "largest_payout": 12400.00,
        "largest_payout_user": "NeonPhantom_99"
    }
}

# Helper to get current user dictionary
def get_current_user():
    if "username" not in session:
        return None
    username = session["username"].lower()
    if username in db["users"]:
        return db["users"][username]
    # Fallback to dynamic user creation if session was kept but user missing
    db["users"][username] = {
        "username": session["username"],
        "balance": 1250.00,
        "winnings": 0.00,
        "bets": 0,
        "win_rate": 0.0,
        "verified": False,
        "role": "USER",
        "avatar": db["users"]["guest"]["avatar"]
    }
    return db["users"][username]

@app.route("/")
def index():
    if "username" not in session:
        return redirect(url_for("login"))
    return redirect(url_for("lobby"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        input_cred = request.form.get("identity", "").strip()
        # Default to cryptowarrior_88 if keyword entered or standard demo user
        if not input_cred:
            input_cred = "guest_user"
        
        normalized = input_cred.lower()
        if "cryptowarrior" in normalized or "crypto" in normalized:
            session["username"] = "CRYPTOWARRIOR_88"
        elif "admin" in normalized:
            session["username"] = "admin"
        else:
            session["username"] = input_cred
            
        # Ensure user exists in database
        username_key = session["username"].lower()
        if username_key not in db["users"]:
            db["users"][username_key] = {
                "username": session["username"],
                "balance": 1250.00,
                "winnings": 0.00,
                "bets": 0,
                "win_rate": 0.0,
                "verified": False,
                "role": "USER",
                "avatar": db["users"]["guest"]["avatar"]
            }
        
        # Admin bypass
        if db["users"][username_key]["role"] == "ADMIN":
            return redirect(url_for("admin_dashboard"))
            
        return redirect(url_for("lobby"))
        
    return render_template("auth_onboarding.html")

@app.route("/lobby")
def lobby():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    if user["role"] == "ADMIN":
        return redirect(url_for("admin_dashboard"))
    return render_template("dashboard_lobby.html", user=user)

@app.route("/game/stack")
def stack_game():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    return render_template("stack_game.html", user=user)

@app.route("/game/spinwin")
def spinwin_game():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    return render_template("spin_win.html", user=user)

@app.route("/game/dice")
def dice_game():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    return render_template("dice_game.html", user=user)

@app.route("/game/mines")
def mines_game():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    return render_template("mines_game.html", user=user)

@app.route("/wallet")
def wallet():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
        
    # Get user specific transactions
    user_txs = [tx for tx in db["transactions"] if tx["username"].lower() == user["username"].lower()]
    # Add pending withdrawals for this user in recent history format
    for p in db["pending_approvals"]:
        if p["username"].lower() == user["username"].lower():
            user_txs.insert(0, {
                "id": p["id"],
                "username": p["username"],
                "title": f"{p['type'].capitalize()} Request",
                "amount": -p["amount"] if p["type"] == "WITHDRAWAL" else p["amount"],
                "type": p["type"].lower(),
                "status": "Pending",
                "time": p["time"]
            })
            
    return render_template("wallet_transactions.html", user=user, transactions=user_txs)

@app.route("/profile")
def profile():
    user = get_current_user()
    if not user:
        return redirect(url_for("login"))
    return render_template("user_profile.html", user=user)

@app.route("/admin")
def admin_dashboard():
    # Allow simple access to admin dashboard
    admin_user = db["users"]["admin"]
    pending = db["pending_approvals"]
    
    # Collect all non-admin users for list
    all_users = [u for u in db["users"].values() if u["role"] != "ADMIN"]
    
    return render_template("admin_dashboard.html", 
                           admin=admin_user, 
                           pending_approvals=pending, 
                           users=all_users, 
                           stats=db["admin_stats"])

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# API Endpoints for Transactions
@app.route("/api/deposit", methods=["POST"])
def deposit():
    user = get_current_user()
    if not user:
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    try:
        amount = float(request.form.get("amount", 0))
        if amount <= 0:
            return jsonify({"success": False, "error": "Invalid amount"}), 400
            
        user["balance"] += amount
        
        # Log transaction
        tx_id = "tx_" + str(uuid.uuid4())[:8]
        time_str = datetime.now().strftime("%I:%M %p")
        db["transactions"].insert(0, {
            "id": tx_id,
            "username": user["username"],
            "title": "Deposit via UPI",
            "amount": amount,
            "type": "deposit",
            "status": "Completed",
            "time": f"Today, {time_str}"
        })
        
        # Update admin revenue
        db["admin_stats"]["revenue_24h"] += amount
        
        return jsonify({"success": True, "new_balance": user["balance"]})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/withdraw", methods=["POST"])
def withdraw():
    user = get_current_user()
    if not user:
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    try:
        amount = float(request.form.get("amount", 0))
        if amount <= 0:
            return jsonify({"success": False, "error": "Invalid amount"}), 400
            
        if user["balance"] < amount:
            return jsonify({"success": False, "error": "Insufficient balance"}), 400
            
        # Deduct balance immediately
        user["balance"] -= amount
        
        # Create pending approval
        tx_id = "tx_" + str(uuid.uuid4())[:8]
        time_str = datetime.now().strftime("%d %b, %I:%M %p")
        
        db["pending_approvals"].insert(0, {
            "id": tx_id,
            "username": user["username"],
            "amount": amount,
            "type": "WITHDRAWAL",
            "method": "UPI (Auto Wallet)",
            "status": "Pending",
            "time": time_str
        })
        
        return jsonify({"success": True, "new_balance": user["balance"]})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# API Endpoints for Admin Actions
@app.route("/api/admin/approve/<tx_id>", methods=["POST"])
def admin_approve(tx_id):
    # Find in pending
    found = None
    for p in db["pending_approvals"]:
        if p["id"] == tx_id:
            found = p
            break
            
    if not found:
        return jsonify({"success": False, "error": "Transaction not found"}), 404
        
    # Remove from pending
    db["pending_approvals"].remove(found)
    
    # Check transaction type
    if found["type"] == "WITHDRAWAL":
        # Amount was already deducted from user on request, so we just log it as completed
        db["transactions"].insert(0, {
            "id": found["id"],
            "username": found["username"],
            "title": "Withdrawal",
            "amount": -found["amount"],
            "type": "withdrawal",
            "status": "Completed",
            "time": datetime.now().strftime("%d %b, %I:%M %p")
        })
    elif found["type"] == "DEPOSIT":
        # For deposits requiring manual verification, add money to user now
        target_username = found["username"].lower()
        if target_username in db["users"]:
            db["users"][target_username]["balance"] += found["amount"]
            db["admin_stats"]["revenue_24h"] += found["amount"]
            
        db["transactions"].insert(0, {
            "id": found["id"],
            "username": found["username"],
            "title": "Deposit Approved",
            "amount": found["amount"],
            "type": "deposit",
            "status": "Completed",
            "time": datetime.now().strftime("%d %b, %I:%M %p")
        })
        
    return jsonify({"success": True})

@app.route("/api/admin/decline/<tx_id>", methods=["POST"])
def admin_decline(tx_id):
    # Find in pending
    found = None
    for p in db["pending_approvals"]:
        if p["id"] == tx_id:
            found = p
            break
            
    if not found:
        return jsonify({"success": False, "error": "Transaction not found"}), 404
        
    # Remove from pending
    db["pending_approvals"].remove(found)
    
    # If it was a withdrawal, refund user
    if found["type"] == "WITHDRAWAL":
        target_username = found["username"].lower()
        if target_username in db["users"]:
            db["users"][target_username]["balance"] += found["amount"]
            
        db["transactions"].insert(0, {
            "id": found["id"],
            "username": found["username"],
            "title": "Withdrawal Declined (Refunded)",
            "amount": found["amount"],
            "type": "refund",
            "status": "Declined",
            "time": datetime.now().strftime("%d %b, %I:%M %p")
        })
    elif found["type"] == "DEPOSIT":
        db["transactions"].insert(0, {
            "id": found["id"],
            "username": found["username"],
            "title": "Deposit Declined",
            "amount": found["amount"],
            "type": "deposit",
            "status": "Failed",
            "time": datetime.now().strftime("%d %b, %I:%M %p")
        })
        
    return jsonify({"success": True})

# API Endpoints for Stack Game
@app.route("/api/game/stack/bet", methods=["POST"])
def game_bet():
    user = get_current_user()
    if not user:
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    try:
        bet_amount = float(request.json.get("bet_amount", 0))
        if bet_amount <= 0:
            return jsonify({"success": False, "error": "Invalid bet amount"}), 400
            
        if user["balance"] < bet_amount:
            return jsonify({"success": False, "error": "Insufficient balance"}), 400
            
        # Deduct bet amount
        user["balance"] -= bet_amount
        user["bets"] += 1
        
        # Log bet entry in transactions
        tx_id = "tx_" + str(uuid.uuid4())[:8]
        db["transactions"].insert(0, {
            "id": tx_id,
            "username": user["username"],
            "title": "Game Bet: Stack",
            "amount": -bet_amount,
            "type": "game_entry",
            "status": "Completed",
            "time": "Just now"
        })
        
        return jsonify({"success": True, "new_balance": user["balance"]})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/game/stack/cashout", methods=["POST"])
def game_cashout():
    user = get_current_user()
    if not user:
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    try:
        payout = float(request.json.get("payout", 0))
        multiplier = float(request.json.get("multiplier", 1.0))
        
        if payout <= 0:
            return jsonify({"success": False, "error": "Invalid payout amount"}), 400
            
        # Add winnings and update stats
        user["balance"] += payout
        user["winnings"] += payout
        
        # Calculate new win rate
        # Let's say win rate increases slightly for a successful cashout
        # Just incrementing wins and total bets
        total_bets = user["bets"]
        if total_bets > 0:
            # Fake/update win rate
            user["win_rate"] = min(95.0, round(((user["win_rate"] * (total_bets - 1)) + 100) / total_bets, 1))
            
        # Log payout
        tx_id = "tx_" + str(uuid.uuid4())[:8]
        db["transactions"].insert(0, {
            "id": tx_id,
            "username": user["username"],
            "title": f"Win Cashout: Stack ({multiplier}x)",
            "amount": payout,
            "type": "game_win",
            "status": "Completed",
            "time": "Just now"
        })
        
        # Check if this is the largest payout
        if payout > db["admin_stats"]["largest_payout"]:
            db["admin_stats"]["largest_payout"] = payout
            db["admin_stats"]["largest_payout_user"] = user["username"]
            
        return jsonify({"success": True, "new_balance": user["balance"]})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# API Endpoints for Spin Win Game
@app.route("/api/game/spinwin/bet", methods=["POST"])
def game_spinwin_bet():
    user = get_current_user()
    if not user:
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    try:
        bet_amount = float(request.json.get("bet_amount", 0))
        if bet_amount <= 0:
            return jsonify({"success": False, "error": "Invalid bet amount"}), 400
            
        if user["balance"] < bet_amount:
            return jsonify({"success": False, "error": "Insufficient balance"}), 400
            
        # Deduct bet amount
        user["balance"] -= bet_amount
        user["bets"] += 1
        
        # Log bet entry in transactions
        tx_id = "tx_" + str(uuid.uuid4())[:8]
        db["transactions"].insert(0, {
            "id": tx_id,
            "username": user["username"],
            "title": "Game Bet: Spin Win",
            "amount": -bet_amount,
            "type": "game_entry",
            "status": "Completed",
            "time": "Just now"
        })
        
        return jsonify({"success": True, "new_balance": user["balance"]})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/game/spinwin/win", methods=["POST"])
def game_spinwin_win():
    user = get_current_user()
    if not user:
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    try:
        payout = float(request.json.get("payout", 0))
        multiplier = float(request.json.get("multiplier", 1.0))
        
        # Add winnings and update stats
        user["balance"] += payout
        user["winnings"] += payout
        
        total_bets = user["bets"]
        if total_bets > 0 and payout > 0:
            user["win_rate"] = min(95.0, round(((user["win_rate"] * (total_bets - 1)) + 100) / total_bets, 1))
            
        # Log payout
        tx_id = "tx_" + str(uuid.uuid4())[:8]
        db["transactions"].insert(0, {
            "id": tx_id,
            "username": user["username"],
            "title": f"Win Spin Win ({multiplier}x)",
            "amount": payout,
            "type": "game_win",
            "status": "Completed",
            "time": "Just now"
        })
        
        # Check if this is the largest payout
        if payout > db["admin_stats"]["largest_payout"]:
            db["admin_stats"]["largest_payout"] = payout
            db["admin_stats"]["largest_payout_user"] = user["username"]
            
        return jsonify({"success": True, "new_balance": user["balance"]})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# API Endpoints for Dice Game
@app.route("/api/game/dice/bet", methods=["POST"])
def game_dice_bet():
    user = get_current_user()
    if not user:
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    try:
        bet_amount = float(request.json.get("bet_amount", 0))
        if bet_amount <= 0:
            return jsonify({"success": False, "error": "Invalid bet amount"}), 400
            
        if user["balance"] < bet_amount:
            return jsonify({"success": False, "error": "Insufficient balance"}), 400
            
        # Deduct bet amount
        user["balance"] -= bet_amount
        user["bets"] += 1
        
        # Log bet entry in transactions
        tx_id = "tx_" + str(uuid.uuid4())[:8]
        db["transactions"].insert(0, {
            "id": tx_id,
            "username": user["username"],
            "title": "Game Bet: Dice",
            "amount": -bet_amount,
            "type": "game_entry",
            "status": "Completed",
            "time": "Just now"
        })
        
        return jsonify({"success": True, "new_balance": user["balance"]})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/game/dice/win", methods=["POST"])
def game_dice_win():
    user = get_current_user()
    if not user:
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    try:
        payout = float(request.json.get("payout", 0))
        multiplier = float(request.json.get("multiplier", 1.0))
        
        # Add winnings and update stats
        user["balance"] += payout
        user["winnings"] += payout
        
        total_bets = user["bets"]
        if total_bets > 0 and payout > 0:
            user["win_rate"] = min(95.0, round(((user["win_rate"] * (total_bets - 1)) + 100) / total_bets, 1))
            
        # Log payout
        tx_id = "tx_" + str(uuid.uuid4())[:8]
        db["transactions"].insert(0, {
            "id": tx_id,
            "username": user["username"],
            "title": f"Win Dice ({multiplier}x)",
            "amount": payout,
            "type": "game_win",
            "status": "Completed",
            "time": "Just now"
        })
        
        # Check if this is the largest payout
        if payout > db["admin_stats"]["largest_payout"]:
            db["admin_stats"]["largest_payout"] = payout
            db["admin_stats"]["largest_payout_user"] = user["username"]
            
        return jsonify({"success": True, "new_balance": user["balance"]})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# API Endpoints for Mines Game
@app.route("/api/game/mines/bet", methods=["POST"])
def game_mines_bet():
    user = get_current_user()
    if not user:
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    try:
        bet_amount = float(request.json.get("bet_amount", 0))
        if bet_amount <= 0:
            return jsonify({"success": False, "error": "Invalid bet amount"}), 400
            
        if user["balance"] < bet_amount:
            return jsonify({"success": False, "error": "Insufficient balance"}), 400
            
        # Deduct bet amount
        user["balance"] -= bet_amount
        user["bets"] += 1
        
        # Log bet entry in transactions
        tx_id = "tx_" + str(uuid.uuid4())[:8]
        db["transactions"].insert(0, {
            "id": tx_id,
            "username": user["username"],
            "title": "Game Bet: Mines",
            "amount": -bet_amount,
            "type": "game_entry",
            "status": "Completed",
            "time": "Just now"
        })
        
        return jsonify({"success": True, "new_balance": user["balance"]})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/game/mines/cashout", methods=["POST"])
def game_mines_cashout():
    user = get_current_user()
    if not user:
        return jsonify({"success": False, "error": "Not authenticated"}), 401
        
    try:
        payout = float(request.json.get("payout", 0))
        multiplier = float(request.json.get("multiplier", 1.0))
        
        # Add winnings and update stats
        user["balance"] += payout
        user["winnings"] += payout
        
        total_bets = user["bets"]
        if total_bets > 0 and payout > 0:
            user["win_rate"] = min(95.0, round(((user["win_rate"] * (total_bets - 1)) + 100) / total_bets, 1))
            
        # Log payout
        tx_id = "tx_" + str(uuid.uuid4())[:8]
        db["transactions"].insert(0, {
            "id": tx_id,
            "username": user["username"],
            "title": f"Win Mines ({multiplier}x)",
            "amount": payout,
            "type": "game_win",
            "status": "Completed",
            "time": "Just now"
        })
        
        # Check if this is the largest payout
        if payout > db["admin_stats"]["largest_payout"]:
            db["admin_stats"]["largest_payout"] = payout
            db["admin_stats"]["largest_payout_user"] = user["username"]
            
        return jsonify({"success": True, "new_balance": user["balance"]})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
    # Ensure templates directory exists
    os.makedirs("templates", exist_ok=True)
    app.run(debug=True, host="0.0.0.0", port=5000)
