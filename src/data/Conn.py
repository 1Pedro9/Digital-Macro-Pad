import os
import sqlite3


class Conn:

    def __init__(self, path):
        self.conn = sqlite3.connect(path)
        self.cursor = self.conn.cursor()
    
    def fetch(self, sql, params=None):
        if params is None:
            self.cursor.execute(str(sql))
        else:
            self.cursor.execute(str(sql), params)
        return self.cursor.fetchall()
