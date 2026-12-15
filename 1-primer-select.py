import os
from dotenv import load_dotenv
import snowflake.connector

load_dotenv()

conn = snowflake.connector.connect(
    account=os.getenv('SNOWFLAKE_ACCOUNT'),
    user=os.getenv('SNOWFLAKE_USER'),
    password=os.getenv('SNOWFLAKE_PASSWORD'),
    role=os.getenv('SNOWFLAKE_ROLE'),
    warehouse=os.getenv('SNOWFLAKE_WAREHOUSE'),
    database=os.getenv('SNOWFLAKE_DATABASE'),
    schema=os.getenv('SNOWFLAKE_SCHEMA'),
)

cur = conn.cursor()
print("\u2705 Conectado a Snowflake\n")
# 1. SELECT * — ver todas las columnas
cur.execute("""SELECT *
FROM CUSTOMER
LIMIT 5""")
print("1. SELECT * — primeras 5 filas:")
for row in cur.fetchall():
    print(f"  {row[1]:30s} | Saldo: ${row[5]:>10,.2f} | Segmento: {row[6]}")

# 2. Seleccionar columnas específicas
cur.execute("""SELECT c_name, c_acctbal
FROM CUSTOMER
LIMIT 5""")
print("\n2. SELECT c_name, c_acctbal:")
for row in cur.fetchall():
    print(f"  {row[0]:30s} | ${row[1]:>10.2f}")

# 3. Tres columnas con propósito
cur.execute("""SELECT c_name, c_mktsegment, c_nationkey
FROM CUSTOMER
LIMIT 8""")
print("\n3. SELECT c_name, c_mktsegment, c_nationkey:")
print(f"{'Nombre':30s} {'Segmento':15s} País")
print("-" * 55)
for row in cur.fetchall():
    print(f"{row[0]:30s} {row[1]:15s} {row[2]}")


cur.close()
conn.close()
print("\n\u2705 Conexión cerrada")
