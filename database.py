import pyodbc

SERVER = "JPC-D-1078-D"
DATABASE = "EPCRiskDB"

def get_connection():

    conn = pyodbc.connect(
        f'''
        DRIVER={{SQL Server}};
        SERVER={SERVER};
        DATABASE={DATABASE};
        Trusted_Connection=yes;
        '''
    )

    return conn