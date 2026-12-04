#!/usr/bin/python3
"""List states that match a name using a parameterized query."""

import sys
from contextlib import closing

import MySQLdb


def main():
    """Print states matching the supplied name in ascending ID order."""
    username, password, database, state_name = sys.argv[1:]
    query = (
        "SELECT id, name FROM states "
        "WHERE BINARY name = %s ORDER BY id ASC"
    )

    connection = MySQLdb.connect(
        host="localhost",
        port=3306,
        user=username,
        passwd=password,
        db=database,
        charset="utf8mb4",
    )
    with closing(connection), closing(connection.cursor()) as cursor:
        cursor.execute(query, (state_name,))
        for row in cursor:
            print(row)


if __name__ == "__main__":
    main()
