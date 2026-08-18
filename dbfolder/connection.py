import mysql.connector
from config.settings import DB_CONFIG

class databaseconnection:
    """Responsible only for crating mysql connections"""

    @staticmethod
    def get_connection():
        return mysql.connector.connect(**DB_CONFIG)


    
