from __future__ import annotations

import json
import os
from pathlib import Path

from dotenv import load_dotenv

from src.google_api import GoogleAdminClient, OrgUnitRequest


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def main() -> None:
    env_path = Path(".env")
    if env_path.exists():
        load_dotenv(env_path)

    client = GoogleAdminClient(
        service_account_file=require_env("GOOGLE_SERVICE_ACCOUNT_FILE"),
        delegated_user=require_env("GOOGLE_ADMIN_USER"),
    )

    response = client.list_org_units(
        OrgUnitRequest(
            customer_id=require_env("GOOGLE_CUSTOMER_ID"),
            org_unit_path=os.getenv("GOOGLE_ORG_UNIT_PATH"),
            org_unit_type=os.getenv("GOOGLE_ORG_UNIT_TYPE", "ALL_INCLUDING_PARENT"),
        )
    )

    print(json.dumps(response, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()