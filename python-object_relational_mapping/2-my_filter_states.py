#!/usr/bin/python3
"""List states whose names match the command-line argument."""

import sys
from contextlib import closing

import MySQLdb


def main():
    """Print matching states in ascending ID order."""
    username, password, database, state_name = sys.argv[1:]
    with closing(MySQLdb.connect(host="localhost", port=3306,
                                 user=username, passwd=password,
                                 db=database, charset="utf8mb4")) as connection:
        with closing(connection.cursor()) as cursor:
            query = (
                "SELECT id, name FROM states "
                "WHERE BINARY name = UNHEX('{}') "
                "ORDER BY id ASC"
            ).format(state_name.encode("utf-8").hex())
            cursor.execute(query)
            for row in cursor:
                print(row)


if __name__ == "__main__":
    main()
