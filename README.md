# ⚖️ FAB Regulatory Reporting Platform

A production-ready, client-facing Streamlit application that replicates the full
HTML prototype — with real role-based access control, maker-checker approval workflow,
data editability, and hooks for connecting to a live data warehouse.

---

## 🗂️ Project Structure

```
fab_platform/
│
├── app.py                     # Entry point — login screen + sidebar routing
│
├── pages/
│   ├── dashboard.py           # Executive Dashboard (read-only KPIs + snapshots)
│   ├── heatmap.py             # Entity × Regime heatmap + Applicability Detail drill-through
│   ├── fields.py              # Instrument Field Explorer
│   ├── exemptions.py          # Exemptions Tracker + add form
│   ├── decisions.py           # Decision Log + add form
│   ├── approvals.py           # Pending Approvals — approve / reject workflow
│   ├── admin.py               # Reference Data Admin (Admin role only)
│   └── upload.py              # Bulk Upload / Import
│
├── data/
│   └── defaults.py            # Seed data + user credentials + role permissions
│
├── utils/
│   ├── session.py             # Auth helpers + session state initialisation
│   ├── theme.py               # Custom CSS dark navy theme
│   └── helpers.py             # Badge HTML, export, shared utilities
│
├── .streamlit/
│   └── config.toml            # Streamlit server + theme config
│
└── requirements.txt
```

---

## 🚀 Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

Opens at **http://localhost:8501**

### Demo credentials

| Username | Password   | Role               | Access                          |
|----------|------------|--------------------|---------------------------------|
| viewer   | viewer123  | CXO Viewer         | Read-only all screens           |
| sarah    | sarah123   | Compliance Editor  | Edit + submit for approval      |
| james    | james123   | Approver           | Edit + approve / reject         |
| ahmed    | ahmed123   | Admin              | Full access + user/regime admin |

---

## 🔐 Role-Based Access Control

| Feature                        | CXO Viewer | Compliance Editor | Approver | Admin |
|-------------------------------|:----------:|:-----------------:|:--------:|:-----:|
| View all screens               | ✅         | ✅                | ✅       | ✅    |
| Edit rationale / status        | ❌         | ✅                | ✅       | ✅    |
| Add exemptions / decisions     | ❌         | ✅                | ✅       | ✅    |
| Submit for approval            | ❌         | ✅                | ✅       | ✅    |
| Approve / reject changes       | ❌         | ❌                | ✅       | ✅    |
| Reference data admin           | ❌         | ❌                | ❌       | ✅    |
| Add / remove regimes           | ❌         | ❌                | ❌       | ✅    |
| Manage users                   | ❌         | ❌                | ❌       | ✅    |
| Bulk upload                    | ❌         | ✅                | ✅       | ✅    |

---

## 🔄 Connecting to a Data Warehouse

All data currently lives in session state (loaded from `data/defaults.py`).
To connect to a live database, replace the getter functions in `data/defaults.py`.

### Option A — PostgreSQL / Azure SQL

```python
from sqlalchemy import create_engine
import pandas as pd
import os

engine = create_engine(os.environ["DATABASE_URL"])
# e.g. postgresql://user:password@host:5432/fabregdb

def get_entities():
    return pd.read_sql("SELECT * FROM entities", engine)

def get_heatmap():
    df = pd.read_sql("SELECT entity_id, regime, status FROM heatmap", engine)
    # Convert to nested dict: {entity_id: {regime: status}}
    result = {}
    for _, row in df.iterrows():
        result.setdefault(row["entity_id"], {})[row["regime"]] = row["status"]
    return result

def get_exemptions():
    return pd.read_sql("SELECT * FROM exemptions ORDER BY id DESC", engine)
```

Store the connection string as a Streamlit secret (see Deployment section).

### Option B — SharePoint / Excel Online (MS ecosystem)

```python
from office365.sharepoint.client_context import ClientContext
import pandas as pd, io

def get_from_sharepoint(filename):
    ctx = ClientContext(SITE_URL).with_credentials(...)
    response = ctx.web.get_file_by_server_relative_url(f"/sites/RegData/{filename}")
    content  = io.BytesIO()
    response.download(content).execute_query()
    return pd.read_excel(content, engine="openpyxl")

def get_entities():
    return get_from_sharepoint("entities.xlsx")
```

### Option C — REST API (if client has an API layer)

```python
import requests, pandas as pd, os

BASE = os.environ["API_BASE_URL"]
HEADERS = {"Authorization": f"Bearer {os.environ['API_TOKEN']}"}

def get_entities():
    return pd.DataFrame(requests.get(f"{BASE}/entities", headers=HEADERS).json())

def get_exemptions():
    return pd.DataFrame(requests.get(f"{BASE}/exemptions", headers=HEADERS).json())
```

### Saving changes back to the database

In each page's form submit handler, add a save call alongside the session state update.
Example in `pages/exemptions.py`:

```python
# After updating session state:
st.session_state.exemptions_df = pd.concat([new_row, st.session_state.exemptions_df], ...)

# Also persist to DB:
new_row.to_sql("exemptions", engine, if_exists="append", index=False)
```

---

## 🔐 Authentication for Production

### Option A — Replace with Azure AD SSO (recommended for A&M clients)

```python
# In utils/session.py — replace authenticate_user() with:
import msal, os

def authenticate_user_azure(token: str) -> dict | None:
    """Validate Azure AD token and return user info."""
    app = msal.ConfidentialClientApplication(
        client_id=os.environ["AZURE_CLIENT_ID"],
        authority=f"https://login.microsoftonline.com/{os.environ['AZURE_TENANT_ID']}",
        client_credential=os.environ["AZURE_CLIENT_SECRET"],
    )
    result = app.acquire_token_on_behalf_of(token, scopes=["User.Read"])
    if "access_token" in result:
        # Fetch user role from Azure AD group membership
        return {"name": result["id_token_claims"]["name"],
                "role": get_role_from_ad_group(result)}
    return None
```

### Option B — streamlit-authenticator (simple password-based)

```bash
pip install streamlit-authenticator
```

```python
import streamlit_authenticator as stauth
# Define hashed credentials and call authenticator.login()
```

---

## 🌐 Deployment

### Streamlit Community Cloud (free, fastest)
1. Push to a **private** GitHub repo
2. Go to share.streamlit.io → New app → select repo → set main file = `app.py`
3. Add secrets in the Streamlit Cloud dashboard (Settings → Secrets):
   ```toml
   DATABASE_URL = "postgresql://..."
   API_TOKEN = "..."
   ```
4. Get a permanent URL like `https://yourname-fab-regulatory.streamlit.app`

### Docker (client self-hosted)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```
```bash
docker build -t fab-regulatory .
docker run -p 8501:8501 --env-file .env fab-regulatory
```

### Azure App Service
```bash
az webapp up --name fab-regulatory --runtime "PYTHON:3.11" --sku B1
# Set startup command in Azure Portal:
# python -m streamlit run app.py --server.port 8000 --server.address 0.0.0.0
```

---

## 📋 Feature Summary

| Feature                              | Status   |
|--------------------------------------|----------|
| Login screen with role selection     | ✅ Built |
| Role-based access (4 roles)          | ✅ Built |
| Executive Dashboard                  | ✅ Built |
| Entity Heatmap (14 entities × 10 regimes) | ✅ Built |
| Applicability Detail drill-through   | ✅ Built |
| Instrument Field Explorer            | ✅ Built |
| Exemptions Tracker + add form        | ✅ Built |
| Decision Log + add form              | ✅ Built |
| Pending Approvals (approve/reject)   | ✅ Built |
| Reference Data Admin                 | ✅ Built |
| Bulk Upload / Import                 | ✅ Built |
| CSV export on every screen           | ✅ Built |
| Global search + entity/regime filter | ✅ Built |
| Dark navy theme matching prototype   | ✅ Built |
| Data warehouse connection hooks      | ✅ Documented |
| Azure AD / SSO authentication        | 🔲 Config needed |
| Persistent database backend          | 🔲 Config needed |
| PDF report export                    | 🔲 Planned |
| Email alerts (expiry / open items)   | 🔲 Planned |
