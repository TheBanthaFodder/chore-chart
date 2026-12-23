import mysql.connector
import json

from mysql.connector import Error 

class Database_conector:
    def __init__(self):
        self.db = mysql.connector.connect(
            host="db",
            user="root",
            password="PASSWORD", # Password ommited for obvious reasons
            database="chore_chart"
        )

    # Boilerplate
    def _execute_write(self, query, params):
        cursor = self.db.cursor()
        try:
            cursor.execute(query, params)
            self.db.commit()
            return {
                "lastrowid" : cursor.lastrowid,
                "rowcount" : cursor.rowcount,
            }
        except:
            self.db.rollback()
            raise
        finally:
            cursor.close()

    def close(self):
        if self.db and self.db.is_connected():
            self.db.close()

    # CRUD OPERATIONS

    # Create Location
    def add_location(self, location_info):
        pass

    # Edit Location
    def edit_location(self, location_info):
        pass

    # Delete Location
    def delete_location(self, location_info):
        pass

    # Create Chore
    def add_chore(self, chore_info):
        pass

    # Edit Chore
    def edit_chore(self, chore_info):
        pass

    # Delete Chore
    def delete_chore(self, chore_info):
        pass


    # Create Chore Assignment
    def add_chore_assignment(self, assignment_info):
        pass

    # Edit Chore Assignment
    def edit_chore_assignment(self, assignment_info):
        pass

    # Delete Chore Assignment
    def delete_chore_assignment(self, assignment_info):
        pass