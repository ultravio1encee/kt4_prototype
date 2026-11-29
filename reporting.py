from __future__ import annotations

import json
from typing import Any


def build_json_report(
    results: list[dict[str, Any]],
    archive_name: str,
    control_json_name: str,
    generated_at: str,
) -> dict[str, Any]:
    report_files = []

    for row in results:
        report_files.append(
            {
                "path": row["path"],
                "status": row["status"],
                "expected_size": row.get("expected_size"),
                "actual_size": row.get("actual_size"),
                "expected_sha256": row.get("expected_sha256"),
                "actual_sha256": row.get("actual_sha256"),
            }
        )

    return {
        "archive": archive_name,
        "control_json": control_json_name,
        "generated_at": generated_at,
        "files": report_files,
    }


def json_report_bytes(
    results: list[dict[str, Any]],
    archive_name: str,
    control_json_name: str,
    generated_at: str,
) -> bytes:
    report = build_json_report(
        results=results,
        archive_name=archive_name,
        control_json_name=control_json_name,
        generated_at=generated_at,
    )
    return json.dumps(
        report,
        ensure_ascii=False,
        indent=2,
    ).encode("utf-8")
