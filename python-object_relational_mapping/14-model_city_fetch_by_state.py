#!/usr/bin/python3
"""List all cities with their state names in ascending city ID order."""

import sys

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from model_state import Base, State
from model_city import City


def main():
    """Print the state name, city ID, and city name for each city."""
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
        cities = (
            session.query(City, State.name)
            .join(State, City.state_id == State.id)
            .order_by(City.id.asc())
        )
        for city, state_name in cities:
            print(f"{state_name}: ({city.id}) {city.name}")


if __name__ == "__main__":
    main()
