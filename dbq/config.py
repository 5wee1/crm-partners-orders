LOGIN = "postgres"
PASSWORD = "123456"
DATABASE_NAME = "mozaika_db"

def get_database_url() -> str:
    return f"postgresql+psycopg://{LOGIN}:{PASSWORD}@localhost:5432/{DATABASE_NAME}"
