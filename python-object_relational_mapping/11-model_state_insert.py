#!/usr/bin/python3
"""Add Louisiana to the states table and print its generated ID."""

import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Save a new Louisiana state and print its ID after the commit."""
    username, password, database = sys.argv[1:]
    url = URL.create(
        "mysql+mysqldb",
        username=username,
        password=password,
        host="localhost",
        port=3306,
        database=database,
    )
    engine = create_engine(url)

    with Session(engine) as session:
        state = State(name="Louisiana")
        session.add(state)
        session.commit()
        print(state.id)


if __name__ == "__main__":
    main()
