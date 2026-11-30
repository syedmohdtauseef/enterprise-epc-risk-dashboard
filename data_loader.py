import pandas as pd
from database import get_connection


def get_training_data():
    conn = get_connection()
    query = """
    SELECT
        PlannedProgress,
        ActualProgress,
        OpenRFI,
        VendorDelay,
        MaterialDelay,
        ManpowerAvailable,
        CostVariance,
        RiskLevel
    FROM ProjectRiskData
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df


def get_dashboard_data():
    conn = get_connection()
    df = pd.read_sql(
        "SELECT * FROM ProjectRiskData",
        conn
    )
    conn.close()
    return df