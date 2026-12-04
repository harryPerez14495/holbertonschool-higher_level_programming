#!/usr/bin/python3
"""List states whose names start with an uppercase N."""

import sys
from contextlib import closing

import MySQLdb


def main():
    """Connect to MySQL and print matching states in ascending ID order."""
    username, password, database = sys.argv[1:]
    with closing(MySQLdb.connect(host="localhost", port=3306,
                                 user=username, passwd=password,
                                 db=database)) as connection:
        with closing(connection.cursor()) as cursor:
            cursor.execute(
                "SELECT id, name FROM states "
                "WHERE BINARY name LIKE 'N%' "
                "ORDER BY id ASC"
            )
            for row in cursor:
                print(row)


if __name__ == "__main__":
    main()
