import mysql.connector
import pandas as pd
from config import DB_CONFIG
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CricketDatabase:
    def __init__(self):
        self.connection = None
        self.connect()
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(**DB_CONFIG)
            logger.info("Database connection established")
        except mysql.connector.Error as err:
            logger.error(f"Database connection failed: {err}")
            raise
    
    def execute_query(self, query, params=None):
        """Execute SQL query and return results"""
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, params)
            results = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            cursor.close()
            return pd.DataFrame(results, columns=columns)
        except mysql.connector.Error as err:
            logger.error(f"Query execution failed: {err}")
            raise
    
    def get_player_data(self, player_name=None, player_type='bat'):
        """Get player-specific data"""
        if player_type == 'bat':
            query = """
            SELECT * FROM cricket_data 
            WHERE bat = %s
            """
        else:
            query = """
            SELECT * FROM cricket_data 
            WHERE bowl = %s
            """
        
        return self.execute_query(query, (player_name,))
    
    def get_condition_data(self, condition_type, condition_value):
        """Get data filtered by specific conditions"""
        query = f"""
        SELECT * FROM cricket_data 
        WHERE {condition_type} = %s
        """
        return self.execute_query(query, (condition_value,))
    
    def get_all_players(self):
        """Get list of all unique players"""
        batters_query = "SELECT DISTINCT bat as player_name FROM cricket_data WHERE bat IS NOT NULL"
        bowlers_query = "SELECT DISTINCT bowl as player_name FROM cricket_data WHERE bowl IS NOT NULL"
        
        batters = self.execute_query(batters_query)
        bowlers = self.execute_query(bowlers_query)
        
        all_players = pd.concat([batters, bowlers]).drop_duplicates()
        return all_players['player_name'].tolist()
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            logger.info("Database connection closed")
