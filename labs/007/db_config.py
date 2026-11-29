import os
from dotenv import load_dotenv
load_dotenv()
DB_CONFIG = dict(host=os.environ["PGHOST"], port=int(os.environ["PGPORT"]), dbname=os.environ["PGDATABASE"], user=os.environ["PGUSER"], password=os.environ["PGPASSWORD"])
