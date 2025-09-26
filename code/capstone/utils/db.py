import sqlite3
import os

SCHEMA = """
CREATE TABLE IF NOT EXISTS devices (
  hostname TEXT PRIMARY KEY,
  mgmt_ip TEXT,
  os TEXT,
  platform TEXT
);
CREATE TABLE IF NOT EXISTS facts (
  hostname TEXT, key TEXT, value TEXT, ts DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS snmp_counters (
  hostname TEXT, oid TEXT, value TEXT, ts DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS changes (
  hostname TEXT, task TEXT, diff TEXT, mode TEXT, ts DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS validations (
  hostname TEXT, check_name TEXT, status TEXT, details TEXT, ts DATETIME DEFAULT CURRENT_TIMESTAMP
);
"""

def ensure_db(path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA)
    conn.commit()
    return conn