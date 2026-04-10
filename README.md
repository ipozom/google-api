# Google Admin SDK - Organizational Units

This project calls the Google Admin SDK Directory API to retrieve organizational units from your Google Workspace tenant using this endpoint:

`GET https://admin.googleapis.com/admin/directory/v1/customer/{customerId}/orgunits`

## Prerequisites

1. Enable the `Admin SDK` API in your Google Cloud project.
2. Create a Google Cloud `Service Account`.
3. Enable `Domain-Wide Delegation` for that service account.
4. Authorize this scope in Google Workspace Admin:

`https://www.googleapis.com/auth/admin.directory.orgunit.readonly`

5. Use a delegated user that has Google Workspace admin permissions.

## Configuration

1. Create a virtual environment.
2. Install the dependencies.
3. Copy `.env.example` to `.env` and fill in the values.

Expected variables:

- `GOOGLE_SERVICE_ACCOUNT_FILE`: absolute path to the downloaded service account JSON key file.
- `GOOGLE_ADMIN_USER`: admin email address to impersonate.
- `GOOGLE_CUSTOMER_ID`: usually `my_customer`.
- `GOOGLE_ORG_UNIT_PATH`: optional. Example: `/` or `/Sales`.
- `GOOGLE_ORG_UNIT_TYPE`: optional. Valid values: `CHILDREN`, `ALL`, `ALL_INCLUDING_PARENT`.

## What Is GOOGLE_SERVICE_ACCOUNT_FILE?

`GOOGLE_SERVICE_ACCOUNT_FILE` must point to the JSON credentials file downloaded from Google Cloud for your service account.

It is not:

- the service account email
- the client ID by itself
- a manually created text file

It is the JSON key file that contains fields similar to these:

```json
{
	"type": "service_account",
	"project_id": "your-project-id",
	"private_key_id": "...",
	"private_key": "-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----\n",
	"client_email": "your-service-account@your-project-id.iam.gserviceaccount.com",
	"client_id": "123456789012345678901",
	"token_uri": "https://oauth2.googleapis.com/token"
}
```

Example:

```env
GOOGLE_SERVICE_ACCOUNT_FILE=C:/secure/google/service-account.json
```

Do not commit this file to source control.

## Where Do I Get It?

In Google Cloud Console:

1. Open your project.
2. Go to `APIs & Services` and make sure `Admin SDK API` is enabled.
3. Go to `IAM & Admin` > `Service Accounts`.
4. Create a new service account or open an existing one.
5. Enable `Domain-wide delegation` for the service account.
6. Open the `Keys` tab.
7. Click `Add Key` > `Create new key`.
8. Choose `JSON`.
9. Download the JSON file and store it in a secure location on your machine.

After that, put the local path of that downloaded file into `GOOGLE_SERVICE_ACCOUNT_FILE`.

## Google Workspace Admin Setup

After creating the service account key, you still need to authorize domain-wide delegation in Google Workspace Admin:

1. Open Google Admin Console.
2. Go to `Security` > `Access and data control` > `API controls` > `Manage Domain Wide Delegation`.
3. Add a new API client.
4. Use the service account `Client ID` from the JSON file.
5. Add this scope:

`https://www.googleapis.com/auth/admin.directory.orgunit.readonly`

Without this step, the API call will usually fail with `401` or `403`.

## Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Output

The script prints the JSON response returned by Google, including the `organizationUnits` collection.

## Notes

- To retrieve all organizational units from the root, use `GOOGLE_CUSTOMER_ID=my_customer` and `GOOGLE_ORG_UNIT_TYPE=ALL_INCLUDING_PARENT`.
- To retrieve only direct children of a specific organizational unit, set `GOOGLE_ORG_UNIT_PATH` and use `CHILDREN`.
- If you receive `401` or `403`, verify domain-wide delegation, the authorized scope, and the delegated admin user's permissions.