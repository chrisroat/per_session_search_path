import os
import random
import string

import pytest

from app import create_app
from app import db as _db
from app.models import User, _create_schema


@pytest.fixture
def app(postgresql):
    db_params = postgresql.info.get_parameters()
    db_conn = "postgresql+psycopg://{user}:@{host}:{port}/{dbname}".format(**db_params)
    os.environ["DATABASE_URL"] = db_conn
    _app = create_app()
    with _app.app_context():
        yield _app


@pytest.fixture
def db(app):
    _create_schema("test")
    yield _db


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture(name="make_user")
def make_user_(db):
    def make_user(role="user"):
        user_id = "".join(random.choice(string.ascii_lowercase) for _ in range(16))
        user = User(name=f"Test{user_id}")
        db.session.add(user)
        db.session.commit()
        return user

    yield make_user


@pytest.fixture
def user(app, make_user):
    with app.app_context():
        return make_user()
