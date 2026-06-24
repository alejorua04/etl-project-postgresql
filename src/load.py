import logging
from pathlib import Path
from src.database import get_connection

path = Path(__file__).resolve().parent.parent

def load(df):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        create_sql = (path / 'sql' / 'create_tables.sql').read_text()
        cursor.execute(create_sql)

        cursor.execute('TRUNCATE TABLE stg_users;')

        rows = list(df.itertuples(index=False,name=None))

        cursor.executemany("""
            INSERT INTO stg_users(
                id,
                name,
                username,
                email,
                address_street,
                address_suite,
                address_city,
                address_zipcode,
                address_geo_lat,
                address_geo_lng,
                phone,
                website,
                company_name,
                company_catchPhrase,
                company_bs             
            )
            VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        rows)

        transform_sql = (path / 'sql' / 'transform_users.sql').read_text()
        cursor.execute(transform_sql)

        conn.commit()
        logging.info(f'Loaded {len(df)} rows')

    except Exception as e:

        conn.rollback()
        logging.exception(f'Error loeading data: {e}')

    finally:

        cursor.close()
        conn.close()