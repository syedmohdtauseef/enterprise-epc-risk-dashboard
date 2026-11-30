CREATE DATABASE EPCRiskDB;
GO

USE EPCRiskDB;
GO

CREATE TABLE ProjectRiskData
(
    ProjectID INT IDENTITY(1,1) PRIMARY KEY,
    ProjectName VARCHAR(200),
    PlannedProgress FLOAT,
    ActualProgress FLOAT,
    OpenRFI INT,
    VendorDelay BIT,
    MaterialDelay BIT,
    ManpowerAvailable FLOAT,
    CostVariance FLOAT,
    RiskLevel VARCHAR(50),
    CreatedDate DATETIME DEFAULT GETDATE()
);
GO