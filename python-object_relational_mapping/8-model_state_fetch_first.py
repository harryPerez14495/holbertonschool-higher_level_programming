#!/usr/bin/python3
"""Display the state with the lowest ID in the database."""

import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Print the first state by ID or Nothing if the table is empty."""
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
        state = session.query(State).order_by(State.id.asc()).first()
        if state is None:
            print("Nothing")
        else:
            print(f"{state.id}: {state.name}")


if __name__ == "__main__":
    main()
