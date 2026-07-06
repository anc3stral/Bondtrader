"""
BondTrader
Database Manager

Release: v0.1.1
"""

import sqlite3
from pathlib import Path

import config


class DatabaseManager:
    """
    Gestisce il database SQLite dell'applicazione.
    """

    def __init__(self):

        self.db_path = Path(config.DATABASE_PATH)

        # crea la cartella se non esiste
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        self.connection = None

    def connect(self):

        self.connection = sqlite3.connect(self.db_path)

        return self.connection

    def close(self):

        if self.connection:

            self.connection.close()

    def create_tables(self):

        cursor = self.connection.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS prices (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            date TEXT UNIQUE,

            open REAL,

            high REAL,

            low REAL,

            close REAL,

            vwap REAL,

            volume REAL

        );
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS indicators (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            date TEXT UNIQUE,

            ma20 REAL,

            std20 REAL,

            rsi14 REAL,

            zscore REAL

        );
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS trades (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            buy_date TEXT,

            sell_date TEXT,

            buy_price REAL,

            sell_price REAL,

            quantity REAL,

            gross_profit REAL,

            net_profit REAL

        );
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS backtests (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            strategy TEXT,

            start_date TEXT,

            end_date TEXT,

            trades INTEGER,

            success_rate REAL,

            total_profit REAL

        );
        """)

        self.connection.commit()