from conftest import FIXTURES

from slidelite.server.session import open_session


def test_speaker_notes_endpoint():
    session = open_session(str(FIXTURES / "notes.pptx"))
    try:
        notes = session.handle("notes/1.txt", {})
        assert notes.status == 200 and notes.body == b"First line\nSecond line"
        assert session.handle("notes/2.txt", {}).body == b""  # slide without notes
        assert b"Overflow check" in session.handle("notes/3.txt", {}).body
        assert session.handle("notes/4.txt", {}).status == 404
        assert session.handle("notes/x.txt", {}).status == 404
    finally:
        session.close()
