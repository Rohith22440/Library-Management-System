"""Book catalog: list and add books."""
from flask import Blueprint, current_app, jsonify, request

from .models import get_db

catalog_bp = Blueprint("catalog", __name__)


@catalog_bp.get("/")
def list_books():
    rows = get_db(current_app.config["DATABASE"]).execute("SELECT * FROM books ORDER BY title").fetchall()
    return jsonify([dict(r) for r in rows])


@catalog_bp.post("/")
def add_book_to_catalog():
    d = request.get_json()
    conn = get_db(current_app.config["DATABASE"])
    conn.execute("INSERT INTO books(title,author,isbn,copies) VALUES(?,?,?,?)", (d["title"], d["author"], d.get("isbn"), d.get("copies", 1)))
    conn.commit()
    return jsonify({"message": "Book added to catalog"}), 201
