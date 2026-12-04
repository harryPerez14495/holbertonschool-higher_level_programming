#!/usr/bin/python3
"""List all cities with their state names in ascending city ID order."""

import sys
from contextlib import closing

import MySQLdb


def main():
    """Connect to MySQL and print each city with its state."""
    username, password, database = sys.argv[1:]
    query = (
        "SELECT cities.id, cities.name, states.name "
        "FROM cities "
        "JOIN states ON cities.state_id = states.id "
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
        cursor.execute(query)
        for row in cursor:
            print(row)


if __name__ == "__main__":
    main()
