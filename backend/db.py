import csv
import sqlite3
from pathlib import Path

from .settings import PRODUCT_CSV, SQLITE_PATH


PRODUCT_COLUMNS = [
    "product_id",
    "name",
    "category",
    "concerns",
    "skin_types",
    "age_groups",
    "when_to_use",
    "description",
    "key_ingredients",
    "usage_notes",
    "product_url",
]


def get_connection() -> sqlite3.Connection:
    SQLITE_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(SQLITE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(csv_path: Path = PRODUCT_CSV) -> None:
    conn = get_connection()
    conn.execute("DROP TABLE IF EXISTS products")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            product_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            concerns TEXT NOT NULL,
            skin_types TEXT NOT NULL,
            age_groups TEXT NOT NULL,
            when_to_use TEXT NOT NULL,
            description TEXT NOT NULL,
            key_ingredients TEXT NOT NULL,
            usage_notes TEXT NOT NULL,
            product_url TEXT NOT NULL
        )
        """
    )

    with csv_path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = [{column: row.get(column, "") for column in PRODUCT_COLUMNS} for row in reader]

    conn.executemany(
        """
        INSERT INTO products (
            product_id, name, category, concerns, skin_types, age_groups,
            when_to_use, description, key_ingredients, usage_notes, product_url
        )
        VALUES (
            :product_id, :name, :category, :concerns, :skin_types, :age_groups,
            :when_to_use, :description, :key_ingredients, :usage_notes, :product_url
        )
        """,
        rows,
    )
    conn.commit()
    conn.close()


def fetch_products() -> list[dict]:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM products ORDER BY product_id").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def fetch_product(product_id: str) -> dict | None:
    conn = get_connection()
    row = conn.execute("SELECT * FROM products WHERE product_id = ?", (product_id,)).fetchone()
    conn.close()
    return dict(row) if row else None
