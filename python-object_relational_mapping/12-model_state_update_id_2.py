#!/usr/bin/python3
"""Rename the state with ID 2 to New Mexico."""

import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Find the state by its primary key and save its new name."""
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
        state = session.get(State, 2)
        if state is not None:
            state.name = "New Mexico"
            session.commit()


if __name__ == "__main__":
    main()
