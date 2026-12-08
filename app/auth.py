"""Member login and registration."""
import hashlib
import os
import secrets

from flask import Blueprint, current_app, jsonify, request

from .models import get_db

auth_bp = Blueprint("auth", __name__)


def hash_password(password, salt=None):
    salt = salt or os.urandom(16)
    return salt.hex() + "$" + hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000).hex()


def verify_password(password, stored):
    return hash_password(password, bytes.fromhex(stored.split("$")[0])) == stored


@auth_bp.post("/register")
def register_member():
    d = request.get_json()
    conn = get_db(current_app.config["DATABASE"])
    conn.execute("INSERT INTO members(name,email,password_hash) VALUES(?,?,?)", (d["name"], d["email"], hash_password(d["password"])))
    conn.commit()
    return jsonify({"message": "Member registered"}), 201


@auth_bp.post("/login")
def member_login():
    d = request.get_json()
    row = get_db(current_app.config["DATABASE"]).execute("SELECT * FROM members WHERE email=?", (d["email"],)).fetchone()
    if not row or not verify_password(d["password"], row["password_hash"]):
        return jsonify({"error": "Invalid email or password"}), 401
    return jsonify({"token": secrets.token_urlsafe(32), "member": row["name"], "role": row["role"]})
