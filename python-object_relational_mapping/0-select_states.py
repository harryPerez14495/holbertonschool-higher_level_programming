#!/usr/bin/python3
"""List all states from a MySQL database in ascending ID order."""

import sys
from contextlib import closing

import MySQLdb


def main():
    """Connect using the command-line arguments and print each state."""
    username, password, database = sys.argv[1:]
    with closing(MySQLdb.connect(host="localhost", port=3306,
                                 user=username, passwd=password,
                                 db=database)) as connection:
        with closing(connection.cursor()) as cursor:
            cursor.execute("SELECT id, name FROM states ORDER BY id ASC")
            for row in cursor:
                print(row)


if __name__ == "__main__":
    main()
