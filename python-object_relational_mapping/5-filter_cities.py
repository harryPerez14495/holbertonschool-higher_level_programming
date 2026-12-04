#!/usr/bin/python3
"""List the cities of a given state in ascending city ID order."""

import sys
from contextlib import closing

import MySQLdb


def main():
    """Print the cities of the requested state on one line."""
    username, password, database, state_name = sys.argv[1:]
    query = (
        "SELECT cities.name "
        "FROM cities "
        "JOIN states ON cities.state_id = states.id "
        "WHERE BINARY states.name = %s "
        "ORDER BY cities.id ASC"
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
        print(", ".join(row[0] for row in cursor))


if __name__ == "__main__":
    main()
