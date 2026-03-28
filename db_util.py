import sqlite3
import os
import logger_util

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'ims.db')

log = logger_util.get_logger(__name__)

def execute_query(query, params=(), fetch=False):
    try:
        with sqlite3.connect(DB_PATH) as con:
            cur = con.cursor()
            cur.execute(query, params)
            if fetch:
                return cur.fetchall()
            con.commit()
            return cur.rowcount
            
    except sqlite3.Error as e:
        log.error(f"Database Error: {e} | Query: {query} | Params: {params}")
        raise