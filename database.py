
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL


DATABASE_URL = URL.create(

    drivername='postgresql+psycopg2',

    username='avnadmin',
    password='AVNS_sUNUCFBcy9bssZdRIb3',
    host='pg-3acc2d01-mayson-c85f.e.aivencloud.com',
    port=15220,
    database='defaultdb'
)
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
