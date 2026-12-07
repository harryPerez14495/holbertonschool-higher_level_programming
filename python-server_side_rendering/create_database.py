#!/usr/bin/python3
"""Create and populate the SQLite products database."""

import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).resolve().with_name('products.db')


def create_database():
    """Create the Products table and insert sample data."""
    conn = sqlite3.connect(DB_FILE)

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Products (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price REAL NOT NULL
            )
        """)

        conn.executemany("""
            INSERT OR REPLACE INTO Products
            (id, name, category, price)
            VALUES (?, ?, ?, ?)
        """, [
            (1, 'Laptop', 'Electronics', 799.99),
            (2, 'Coffee Mug', 'Home Goods', 15.99)
        ])

        conn.commit()
    finally:
        conn.close()


if __name__ == '__main__':
    create_database()
