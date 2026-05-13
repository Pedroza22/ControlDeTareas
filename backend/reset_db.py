import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

db_url = os.getenv('DATABASE_URL')

if not db_url:
    print("DATABASE_URL no encontrada en .env")
    exit()

try:
    conn = psycopg2.connect(db_url)
    conn.autocommit = True
    cur = conn.cursor()
    
    # Drop all tables in public schema
    cur.execute("""
        DROP SCHEMA public CASCADE;
        CREATE SCHEMA public;
        GRANT ALL ON SCHEMA public TO postgres;
        GRANT ALL ON SCHEMA public TO public;
    """)
    
    print("Base de datos limpiada exitosamente.")
    cur.close()
    conn.close()
except Exception as e:
    print(f"Error limpiando la base de datos: {e}")
