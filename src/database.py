
import json
import sqlite3
import uuid

from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path


class Database:

    def __init__(self, database_path):
        self.database_path = Path(database_path)

        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.initialize()

    @contextmanager
    def connect(self):

        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row

        try:
            yield connection
            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def initialize(self):

        with self.connect() as connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS audit_records (
                    audit_id TEXT PRIMARY KEY,
                    transcript_id TEXT NOT NULL,
                    policy_version TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    request_json TEXT NOT NULL,
                    result_json TEXT NOT NULL
                )
            """)

            connection.execute("""
                CREATE INDEX IF NOT EXISTS
                idx_audit_created_at
                ON audit_records(created_at)
            """)

    def save_audit(self, request_data, result_data):

        audit_id = str(uuid.uuid4())

        created_at = datetime.now(
            timezone.utc
        ).isoformat()

        stored_result = {
            **result_data,
            "audit_id": audit_id,
            "created_at": created_at
        }

        with self.connect() as connection:

            connection.execute(
                """
                INSERT INTO audit_records (
                    audit_id,
                    transcript_id,
                    policy_version,
                    created_at,
                    request_json,
                    result_json
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    audit_id,
                    result_data["transcript_id"],
                    result_data["policy_version"],
                    created_at,
                    json.dumps(request_data, sort_keys=True),
                    json.dumps(stored_result, sort_keys=True)
                )
            )

        return stored_result

    def get_audit(self, audit_id):

        with self.connect() as connection:

            row = connection.execute(
                """
                SELECT result_json
                FROM audit_records
                WHERE audit_id = ?
                """,
                (audit_id,)
            ).fetchone()

        if row is None:
            return None

        return json.loads(row["result_json"])

    def list_audits(self, limit=50):

        with self.connect() as connection:

            rows = connection.execute(
                """
                SELECT result_json
                FROM audit_records
                ORDER BY created_at DESC, audit_id DESC
                LIMIT ?
                """,
                (limit,)
            ).fetchall()

        return [
            json.loads(row["result_json"])
            for row in rows
        ]
