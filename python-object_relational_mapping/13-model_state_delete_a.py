#!/usr/bin/python3
"""Delete states whose names contain the letter a."""

import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State


def main():
    """Remove matching states from the database and commit the change."""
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
        states = session.query(State).filter(State.name.contains("a"))
        states.delete(synchronize_session=False)
        session.commit()


if __name__ == "__main__":
    main()
