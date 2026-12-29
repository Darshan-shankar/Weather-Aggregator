import pytest

from tests.support.sqlite import SqliteDatabase


@pytest.fixture(scope="session")
def database():
    db = SqliteDatabase().start()
    yield db
    db.stop()


@pytest.fixture
def clean_database(database):
    database.truncate()
    return database
