import streamlit as st
import mysql.connector
from pathlib import Path
def get_connection():
    db=st.secrets["mysql"]

    ca_file=Path(__file__).parent/"isrgrootx1.pem"

    conn=mysql.connector.connect(
        host=db["host"],
        port=int(db["port"]),
        user=db["user"],
        password=db["password"],
        database=db["database"],
        ssl_ca=str(ca_file),
        ssl_verify_cert=True,
        ssl_verify_identity=True,
        use_pure=True
         

    )
    return conn