from app.logger import setup_logger
from database.database import DatabaseManager

logger = setup_logger()

logger.info("=" * 50)
logger.info("BondTrader")
logger.info("Release v0.1.1")
logger.info("=" * 50)

db = DatabaseManager()

db.connect()

db.create_tables()

logger.info("Database creato/verificato")

db.close()

print("\nPronto.\n")