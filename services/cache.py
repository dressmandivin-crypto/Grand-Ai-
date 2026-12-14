import aiosqlite
import json
import time
import os

class SmartCache:
    def __init__(self, database_path):
        self.database_path = database_path

    async def initialize(self):
        os.makedirs(os.path.dirname(self.database_path), exist_ok=True)
        async with aiosqlite.connect(self.database_path) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS api_cache (
                    cache_key TEXT PRIMARY KEY,
                    payload TEXT NOT NULL,
                    expires_at REAL NOT NULL
                )
            """)
            await db.commit()

    async def get(self, key):
        async with aiosqlite.connect(self.database_path) as db:
            async with db.execute(
                "SELECT payload, expires_at FROM api_cache WHERE cache_key=?",
                (key,)
            ) as cursor:
                row = await cursor.fetchone()
        if not row or row[1] < time.time():
            return None
        return json.loads(row[0])

    async def set(self, key, value, ttl):
        async with aiosqlite.connect(self.database_path) as db:
            await db.execute(
                "INSERT OR REPLACE INTO api_cache VALUES (?, ?, ?)",
                (key, json.dumps(value), time.time() + ttl)
            )
            await db.commit()
