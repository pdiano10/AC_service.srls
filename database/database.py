import sqlite3
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE = BASE_DIR / "database" / "database.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS richieste_preventivo (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefono TEXT NOT NULL,
            email TEXT NOT NULL,
            servizio TEXT NOT NULL,
            messaggio TEXT,
            data_invio TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS candidature (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefono TEXT NOT NULL,
            email TEXT NOT NULL,
            citta TEXT NOT NULL,
            esperienza TEXT,
            messaggio TEXT,
            data_invio TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def salva_richiesta_preventivo(nome, telefono, email, servizio, messaggio):
    conn = get_db()
    conn.execute(
        """
        INSERT INTO richieste_preventivo
        (nome, telefono, email, servizio, messaggio, data_invio)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (nome, telefono, email, servizio, messaggio, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()


def salva_candidatura(nome, telefono, email, citta, esperienza, messaggio):
    conn = get_db()
    conn.execute(
        """
        INSERT INTO candidature
        (nome, telefono, email, citta, esperienza, messaggio, data_invio)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (nome, telefono, email, citta, esperienza, messaggio, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()