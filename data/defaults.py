"""
Seed data — mirrors the HTML prototype exactly.
In production: replace each getter with a DB / warehouse query.
Example (PostgreSQL):
    import psycopg2, pandas as pd
    engine = create_engine(os.environ["DATABASE_URL"])
    def get_entities(): return pd.read_sql("SELECT * FROM entities", engine)
"""

import pandas as pd

REGIMES = ["CFTC","EMIR Refit","UK EMIR","MiFIR (EU)","UK MiFIR","SFTR (EU)","UK SFTR","MAS OTC","HKMA OTC","SAMA"]

ROLES = ["CXO Viewer", "Compliance Editor", "Approver", "Admin"]

ROLE_PERMISSIONS = {
    "CXO Viewer":        {"can_edit": False, "can_approve": False, "is_admin": False},
    "Compliance Editor": {"can_edit": True,  "can_approve": False, "is_admin": False},
    "Approver":          {"can_edit": True,  "can_approve": True,  "is_admin": False},
    "Admin":             {"can_edit": True,  "can_approve": True,  "is_admin": True},
}

# ── Credentials (swap with DB auth / Azure AD for production) ──
USERS = {
    "sarah":  {"name": "Sarah Al-Mansouri", "role": "Compliance Editor", "password": "sarah123"},
    "james":  {"name": "James Whitfield",   "role": "Approver",          "password": "james123"},
    "priya":  {"name": "Priya Nair",        "role": "Compliance Editor", "password": "priya123"},
    "ahmed":  {"name": "Ahmed Al-Rashidi",  "role": "Admin",             "password": "ahmed123"},
    "viewer": {"name": "CXO Viewer",        "role": "CXO Viewer",        "password": "viewer123"},
}

def get_entities():
    return pd.DataFrame([
        {"id":1,"name":"Abu Dhabi Head Office","location":"Abu Dhabi","type":"Head Office","regulator":"CBUAE","jurisdiction":"UAE"},
        {"id":2,"name":"ADGM Branch","location":"Abu Dhabi","type":"Branch","regulator":"FSRA","jurisdiction":"UAE"},
        {"id":3,"name":"Paris Subsidiary","location":"Paris","type":"Subsidiary","regulator":"ACPR / AMF","jurisdiction":"France"},
        {"id":4,"name":"London Branch","location":"London","type":"Branch","regulator":"PRA / FCA","jurisdiction":"United Kingdom"},
        {"id":5,"name":"Saudi Operations","location":"Riyadh","type":"Branch","regulator":"SAMA / CMA","jurisdiction":"Saudi Arabia"},
        {"id":6,"name":"FABMISR","location":"Cairo","type":"Subsidiary","regulator":"CBE / FRA","jurisdiction":"Egypt"},
        {"id":7,"name":"Singapore Branch","location":"Singapore","type":"Branch","regulator":"MAS","jurisdiction":"Singapore"},
        {"id":8,"name":"Hong Kong Branch","location":"Hong Kong","type":"Branch","regulator":"HKMA / SFC","jurisdiction":"Hong Kong"},
        {"id":9,"name":"India Branch","location":"Mumbai","type":"Branch","regulator":"RBI / SEBI","jurisdiction":"India"},
        {"id":10,"name":"FAB Private Bank Suisse","location":"Switzerland","type":"Subsidiary","regulator":"FINMA","jurisdiction":"Switzerland"},
        {"id":11,"name":"FAB USA N.V.","location":"New York","type":"Branch","regulator":"NYDFS / CFTC","jurisdiction":"United States"},
        {"id":12,"name":"Malaysia Rep Office","location":"Kuala Lumpur","type":"Representative Office","regulator":"BNM","jurisdiction":"Malaysia"},
        {"id":13,"name":"China Branch Shanghai","location":"Shanghai","type":"Branch","regulator":"PBOC / CBIRC","jurisdiction":"China"},
        {"id":14,"name":"Bahrain Branch","location":"Bahrain","type":"Branch","regulator":"CBB","jurisdiction":"Bahrain"},
    ])

def get_heatmap():
    A, C, N = "Applicable", "Conditional", "Not Applicable"
    return {
        1:  {"CFTC":C,"EMIR Refit":C,"UK EMIR":C,"MiFIR (EU)":N,"UK MiFIR":N,"SFTR (EU)":C,"UK SFTR":C,"MAS OTC":N,"HKMA OTC":N,"SAMA":N},
        2:  {"CFTC":C,"EMIR Refit":N,"UK EMIR":N,"MiFIR (EU)":N,"UK MiFIR":N,"SFTR (EU)":N,"UK SFTR":N,"MAS OTC":N,"HKMA OTC":N,"SAMA":N},
        3:  {"CFTC":C,"EMIR Refit":A,"UK EMIR":N,"MiFIR (EU)":A,"UK MiFIR":N,"SFTR (EU)":A,"UK SFTR":N,"MAS OTC":N,"HKMA OTC":N,"SAMA":N},
        4:  {"CFTC":C,"EMIR Refit":N,"UK EMIR":A,"MiFIR (EU)":N,"UK MiFIR":A,"SFTR (EU)":N,"UK SFTR":A,"MAS OTC":N,"HKMA OTC":N,"SAMA":N},
        5:  {"CFTC":N,"EMIR Refit":N,"UK EMIR":N,"MiFIR (EU)":N,"UK MiFIR":N,"SFTR (EU)":N,"UK SFTR":N,"MAS OTC":N,"HKMA OTC":N,"SAMA":A},
        6:  {"CFTC":N,"EMIR Refit":N,"UK EMIR":N,"MiFIR (EU)":N,"UK MiFIR":N,"SFTR (EU)":N,"UK SFTR":N,"MAS OTC":N,"HKMA OTC":N,"SAMA":N},
        7:  {"CFTC":C,"EMIR Refit":N,"UK EMIR":N,"MiFIR (EU)":N,"UK MiFIR":N,"SFTR (EU)":N,"UK SFTR":N,"MAS OTC":A,"HKMA OTC":N,"SAMA":N},
        8:  {"CFTC":C,"EMIR Refit":N,"UK EMIR":N,"MiFIR (EU)":N,"UK MiFIR":N,"SFTR (EU)":N,"UK SFTR":N,"MAS OTC":N,"HKMA OTC":A,"SAMA":N},
        9:  {"CFTC":N,"EMIR Refit":N,"UK EMIR":N,"MiFIR (EU)":N,"UK MiFIR":N,"SFTR (EU)":N,"UK SFTR":N,"MAS OTC":N,"HKMA OTC":N,"SAMA":N},
        10: {"CFTC":N,"EMIR Refit":C,"UK EMIR":N,"MiFIR (EU)":C,"UK MiFIR":N,"SFTR (EU)":C,"UK SFTR":N,"MAS OTC":N,"HKMA OTC":N,"SAMA":N},
        11: {"CFTC":A,"EMIR Refit":N,"UK EMIR":N,"MiFIR (EU)":N,"UK MiFIR":N,"SFTR (EU)":N,"UK SFTR":N,"MAS OTC":N,"HKMA OTC":N,"SAMA":N},
        12: {"CFTC":N,"EMIR Refit":N,"UK EMIR":N,"MiFIR (EU)":N,"UK MiFIR":N,"SFTR (EU)":N,"UK SFTR":N,"MAS OTC":N,"HKMA OTC":N,"SAMA":N},
        13: {"CFTC":N,"EMIR Refit":N,"UK EMIR":N,"MiFIR (EU)":N,"UK MiFIR":N,"SFTR (EU)":N,"UK SFTR":N,"MAS OTC":N,"HKMA OTC":N,"SAMA":N},
        14: {"CFTC":N,"EMIR Refit":N,"UK EMIR":N,"MiFIR (EU)":N,"UK MiFIR":N,"SFTR (EU)":N,"UK SFTR":N,"MAS OTC":N,"HKMA OTC":N,"SAMA":N},
    }

def get_products():
    return pd.DataFrame([
        {"id":1,"product":"FX Linear","entity":"Abu Dhabi Head Office","regime":"CFTC","rule":"Conditional","required_fields":"UTI,Counterparty LEI,Execution Timestamp,Product Type,Settlement Date","rationale":"Triggers where trades face US persons or fall within cross-border reporting conditions.","review_status":"Approved"},
        {"id":2,"product":"Rates","entity":"Paris Subsidiary","regime":"EMIR Refit","rule":"Applicable","required_fields":"UTI,UPI,Clearing Obligation,Execution Venue,Maturity Date,Collateralisation","rationale":"EU subsidiary booking OTC derivatives within EMIR scope.","review_status":"Approved"},
        {"id":3,"product":"Repo / SFT","entity":"London Branch","regime":"UK SFTR","rule":"Applicable","required_fields":"Master Agreement Type,Collateral Type,Haircut,Reuse Indicator,Termination Date","rationale":"UK branch securities financing transactions fall within UK SFTR reporting perimeter.","review_status":"Approved"},
        {"id":4,"product":"Credit / CDS","entity":"Singapore Branch","regime":"MAS OTC","rule":"Applicable","required_fields":"Counterparty Identifier,Asset Class,Trade Date,Notional Amount,Maturity Date","rationale":"MAS OTC reporting applicable to Singapore branch derivatives activity.","review_status":"Approved"},
        {"id":5,"product":"Equity Derivatives","entity":"Hong Kong Branch","regime":"HKMA OTC","rule":"Applicable","required_fields":"Transaction Reference,Product Category,Execution Date,Counterparty,Underlying Identifier","rationale":"HK branch booking in-scope derivatives with local reporting obligations.","review_status":"Approved"},
        {"id":6,"product":"Structured Finance","entity":"Saudi Operations","regime":"SAMA","rule":"Applicable","required_fields":"Client Classification,Instrument Type,Approval Reference,Booking Entity,Disclosure Status","rationale":"Internal reference mapping for KSA reporting and supervisory governance.","review_status":"Draft"},
        {"id":7,"product":"Commodities","entity":"Abu Dhabi Head Office","regime":"EMIR Refit","rule":"Conditional","required_fields":"Counterparty Country,Commodity Class,Trade Date,Valuation,Collateral","rationale":"Applies where EU-facing counterparties or booking patterns trigger EMIR conditions.","review_status":"Under Review"},
    ])

def get_exemptions():
    return pd.DataFrame([
        {"id":1,"entity":"Abu Dhabi Head Office","regime":"CFTC","exemption":"End-user exception","law_reference":"CFTC 17 CFR Part 50","owner":"Sarah Al-Mansouri","expiry":"2026-09-30","status":"Active","notes":"Applies where hedging criteria are evidenced and approved.","approval_status":"Approved"},
        {"id":2,"entity":"Paris Subsidiary","regime":"EMIR Refit","exemption":"Intragroup reporting relief","law_reference":"EMIR Art. 9","owner":"James Whitfield","expiry":"2026-06-15","status":"Expiring","notes":"Annual validation required.","approval_status":"Approved"},
        {"id":3,"entity":"London Branch","regime":"UK SFTR","exemption":"Limited transitional treatment","law_reference":"UK SFTR RTS","owner":"Priya Nair","expiry":"2026-05-10","status":"Expiring","notes":"Requires legal confirmation on continuation.","approval_status":"Under Review"},
        {"id":4,"entity":"Singapore Branch","regime":"MAS OTC","exemption":"Threshold-based exclusion","law_reference":"MAS OTC Rules","owner":"Ahmed Al-Rashidi","expiry":"2026-12-31","status":"Active","notes":"Monitor monthly threshold usage.","approval_status":"Approved"},
    ])

def get_decisions():
    return pd.DataFrame([
        {"id":1,"date":"2026-02-12","entity":"Abu Dhabi Head Office","regime":"CFTC","question":"Should cross-border trades with US persons be classified as conditional rather than directly applicable?","outcome":"Approved","owner":"Sarah Al-Mansouri","rationale":"Retained as Conditional because applicability depends on counterparty and execution facts.","status":"Closed"},
        {"id":2,"date":"2026-02-18","entity":"Paris Subsidiary","regime":"EMIR Refit","question":"Should MiFIR and EMIR mappings be maintained independently for EU branch activities?","outcome":"Approved","owner":"James Whitfield","rationale":"Yes. Transaction reporting and derivative reporting are separate obligations and must remain distinct.","status":"Closed"},
        {"id":3,"date":"2026-02-20","entity":"Saudi Operations","regime":"SAMA","question":"Should local product governance fields be captured in the platform even where reporting is not transaction-level?","outcome":"Open","owner":"Ahmed Al-Rashidi","rationale":"Pending compliance sign-off on data dictionary.","status":"Open"},
    ])

def get_approvals():
    return pd.DataFrame([
        {"id":101,"item_type":"Applicability Change","submitted_by":"Priya Nair","submission_date":"2026-02-22","entity":"London Branch","regime":"UK SFTR","summary":"Change rationale and review date for UK SFTR applicability.","priority":"High","status":"Pending"},
        {"id":102,"item_type":"Exemption Renewal","submitted_by":"James Whitfield","submission_date":"2026-02-23","entity":"Paris Subsidiary","regime":"EMIR Refit","summary":"Renew intragroup reporting relief and attach annual validation evidence.","priority":"High","status":"Pending"},
        {"id":103,"item_type":"Field Mapping Change","submitted_by":"Ahmed Al-Rashidi","submission_date":"2026-02-24","entity":"Saudi Operations","regime":"SAMA","summary":"Add product governance fields for structured finance workflow.","priority":"Medium","status":"Pending"},
    ])

def get_users():
    return pd.DataFrame([
        {"name":"Sarah Al-Mansouri","role":"Compliance Editor","username":"sarah"},
        {"name":"James Whitfield","role":"Approver","username":"james"},
        {"name":"Priya Nair","role":"Compliance Editor","username":"priya"},
        {"name":"Ahmed Al-Rashidi","role":"Admin","username":"ahmed"},
        {"name":"CXO Viewer","role":"CXO Viewer","username":"viewer"},
    ])
