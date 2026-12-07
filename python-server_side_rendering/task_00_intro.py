#!/usr/bin/python3
"""Generate personalized invitation files."""

import logging


def generate_invitations(template, attendees):
    """Generate invitations from a template and attendee data."""
    if not isinstance(template, str):
        logging.error("Invalid input: template must be a string.")
        return

    if not isinstance(attendees, list) or not all(
            isinstance(attendee, dict) for attendee in attendees):
        logging.error(
            "Invalid input: attendees must be a list of dictionaries."
        )
        return

    if not template:
        logging.error("Template is empty, no output files generated.")
        return

    if not attendees:
        logging.error("No data provided, no output files generated.")
        return

    fields = ("name", "event_title", "event_date", "event_location")

    for index, attendee in enumerate(attendees, start=1):
        invitation = template

        for field in fields:
            value = attendee.get(field)

            if value is None:
                value = "N/A"

            invitation = invitation.replace(
                "{" + field + "}", str(value)
            )

        filename = "output_{}.txt".format(index)

        try:
            with open(filename, "w", encoding="utf-8") as file:
                file.write(invitation)
        except OSError as error:
            logging.error("Error writing %s: %s", filename, error)

