from sqlalchemy import Column, Integer, String, text

from app import db


def _create_schema(schema_name):
    """Create a new tenant: add schema and create tables."""
    db.session.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema_name}"))
    db.session.execute(text(f"SET search_path TO {schema_name}"))
    db.session.commit()
    db.create_all()
    # TODO: Use original search_path
    db.session.execute(text('SET search_path TO "$user", public'))
    db.session.commit()


class User(db.Model):
    """User who logs on to the application and will mail postcards."""

    __table_args__ = {"schema": None}

    id = Column(Integer, primary_key=True, autoincrement=True)

    name = Column(String, nullable=False)
