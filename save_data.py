from database import get_connection

def save_prediction(
    project_name,
    planned,
    actual,
    rfi,
    vendor,
    material,
    manpower,
    variance,
    risk
):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO ProjectRiskData
        (
            ProjectName,
            PlannedProgress,
            ActualProgress,
            OpenRFI,
            VendorDelay,
            MaterialDelay,
            ManpowerAvailable,
            CostVariance,
            RiskLevel
        )
        VALUES(?,?,?,?,?,?,?,?,?)
        """,
        (
            project_name,
            planned,
            actual,
            rfi,
            vendor,
            material,
            manpower,
            variance,
            risk
        )
    )
    conn.commit()
    conn.close()