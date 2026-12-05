
import argparse
import json
import os

from pathlib import Path

import uvicorn

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from src.schemas import AuditRequest
from src.audit_service import AuditService
from src.database import Database


BASE_DIR = Path(__file__).resolve().parent.parent

POLICY_FILE = BASE_DIR / "policies" / "safety_policies.json"
SAMPLE_FILE = BASE_DIR / "data" / "sample_transcripts.json"
FRONTEND_DIR = BASE_DIR / "frontend"

DEFAULT_DB = BASE_DIR / "data" / "vigilantis.db"


def create_app(database_path=None, policy_file=None):

    if database_path is None:
        database_path = os.getenv(
            "VIGILANTIS_DB_PATH",
            str(DEFAULT_DB)
        )

    if policy_file is None:
        policy_file = POLICY_FILE

    app = FastAPI(
        title="VIGILANTIS",
        description="Evidence-Driven Voice Agent Safety Intelligence",
        version="1.0.0"
    )

    database = Database(database_path)
    audit_service = AuditService(policy_file)

    app.state.database = database
    app.state.audit_service = audit_service

    app.mount(
        "/static",
        StaticFiles(directory=str(FRONTEND_DIR)),
        name="static"
    )

    @app.get("/")
    def dashboard():
        return FileResponse(FRONTEND_DIR / "index.html")

    @app.get("/health")
    def health():
        return {
            "application": "VIGILANTIS",
            "status": "healthy",
            "policy_version": audit_service.engine.version
        }

    @app.post("/audit")
    def create_audit(request: AuditRequest):

        try:
            result = audit_service.audit(request)

            stored_result = database.save_audit(
                request.model_dump(mode="json"),
                result
            )

            return stored_result

        except ValueError as error:
            raise HTTPException(
                status_code=400,
                detail=str(error)
            )

    @app.get("/audits")
    def get_audit_history(
        limit: int = Query(default=50, ge=1, le=100)
    ):
        return {
            "audits": database.list_audits(limit)
        }

    @app.get("/audits/{audit_id}")
    def get_audit_details(audit_id: str):

        result = database.get_audit(audit_id)

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Audit record not found."
            )

        return result

    return app


app = create_app()


def run_sample():

    service = AuditService(POLICY_FILE)

    database = Database(
        os.getenv("VIGILANTIS_DB_PATH", str(DEFAULT_DB))
    )

    with SAMPLE_FILE.open("r", encoding="utf-8") as file:
        samples = json.load(file)

    results = []

    for sample in samples:

        request = AuditRequest.model_validate(sample)

        result = service.audit(request)

        stored = database.save_audit(
            request.model_dump(mode="json"),
            result
        )

        results.append(stored)

    print("\n========== VIGILANTIS AUDIT REPORT ==========\n")

    for result in results:
        print(f"Transcript: {result['transcript_id']}")
        print(f"Status: {result['status']}")
        print(f"Violations: {result['violation_count']}")
        print(f"Policy version: {result['policy_version']}")
        print("-" * 45)

    print(f"\nTotal transcripts audited: {len(results)}")
    print("Audit execution completed successfully.")


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--sample",
        action="store_true",
        help="Audit the bundled sample transcripts and exit."
    )

    args = parser.parse_args()

    if args.sample:
        run_sample()
    else:
        uvicorn.run(
            app,
            host="127.0.0.1",
            port=8000
        )
