"""Small SQLite-backed JSON repository shared by domain repositories."""
import json
import sqlite3
from dataclasses import asdict, is_dataclass
from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from pathlib import Path


class SQLiteRepository:
    def __init__(self, db_path='data/ps107.db', table='records'):
        self.db_path = str(db_path)
        self.table = table
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as con:
            con.execute(f'''CREATE TABLE IF NOT EXISTS {self.table} (
                id TEXT PRIMARY KEY, payload TEXT NOT NULL)''')

    def _connect(self):
        return sqlite3.connect(self.db_path)

    @staticmethod
    def _encode(value):
        if isinstance(value, (date, datetime)):
            return value.isoformat()
        if isinstance(value, Decimal):
            return str(value)
        if isinstance(value, Enum):
            return value.value
        raise TypeError(f'Cannot serialize {type(value).__name__}')

    def save(self, record_id, record):
        payload = asdict(record) if is_dataclass(record) else record
        encoded = json.dumps(payload, default=self._encode)
        with self._connect() as con:
            con.execute(f'INSERT INTO {self.table}(id,payload) VALUES(?,?) '
                        'ON CONFLICT(id) DO UPDATE SET payload=excluded.payload',
                        (str(record_id), encoded))
        return record

    def get(self, record_id):
        with self._connect() as con:
            row = con.execute(f'SELECT payload FROM {self.table} WHERE id=?',
                              (str(record_id),)).fetchone()
        return json.loads(row[0]) if row else None

    def get_all(self):
        with self._connect() as con:
            rows = con.execute(f'SELECT payload FROM {self.table} ORDER BY id').fetchall()
        return [json.loads(row[0]) for row in rows]

    def delete(self, record_id):
        with self._connect() as con:
            cur = con.execute(f'DELETE FROM {self.table} WHERE id=?', (str(record_id),))
        return cur.rowcount > 0
