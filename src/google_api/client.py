from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from google.auth.transport.requests import AuthorizedSession
from google.oauth2 import service_account


ORG_UNIT_SCOPE = "https://www.googleapis.com/auth/admin.directory.orgunit.readonly"


@dataclass(frozen=True)
class OrgUnitRequest:
    customer_id: str
    org_unit_path: str | None = None
    org_unit_type: str = "ALL_INCLUDING_PARENT"


class GoogleAdminClient:
    def __init__(self, service_account_file: str, delegated_user: str) -> None:
        credentials = service_account.Credentials.from_service_account_file(
            service_account_file,
            scopes=[ORG_UNIT_SCOPE],
        )
        delegated_credentials = credentials.with_subject(delegated_user)
        self._session = AuthorizedSession(delegated_credentials)

    def list_org_units(self, request: OrgUnitRequest) -> dict[str, Any]:
        endpoint = (
            "https://admin.googleapis.com/admin/directory/v1/customer/"
            f"{request.customer_id}/orgunits"
        )

        params = {"type": request.org_unit_type}
        if request.org_unit_path:
            params["orgUnitPath"] = request.org_unit_path

        response = self._session.get(endpoint, params=params, timeout=30)
        response.raise_for_status()
        return response.json()