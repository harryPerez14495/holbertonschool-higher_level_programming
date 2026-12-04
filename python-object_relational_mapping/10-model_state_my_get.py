#!/usr/bin/python3
"""Find a state by name and print its ID."""

import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Print the matching state's ID or Not found if it does not exist."""
    username, password, database, state_name = sys.argv[1:]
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
        state = session.query(State).filter_by(name=state_name).first()
        print(state.id if state is not None else "Not found")


if __name__ == "__main__":
    main()
