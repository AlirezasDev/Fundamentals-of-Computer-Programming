import os
import tempfile
import pytest
from app import app


@pytest.fixture
def client():
    db_fd, db_path = tempfile.mkstemp(suffix=".db")
    app.config["TESTING"] = True
    app.config["DATABASE"] = db_path
    with app.test_client() as client:
        yield client
    os.close(db_fd)
    os.unlink(db_path)


def test_add_search_and_delete_book(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"No books found." in res.data

    res = client.post(
        "/add",
        data={
            "title": "The C Programming Language",
            "author": "Kernighan and Ritchie",
            "publisher": "Prentice Hall",
            "price": "45",
        },
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"The C Programming Language" in res.data

    res = client.get("/?q=Kernighan")
    assert b"The C Programming Language" in res.data

    res = client.get("/?q=NonExistent")
    assert b"No books found." in res.data

    res = client.post("/delete/1", follow_redirects=True)
    assert b"No books found." in res.data
