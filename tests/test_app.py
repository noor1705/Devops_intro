from app import get_messages


def test_get_messages():
    assert get_messages() == ["hello", "bye", "bye"]


def test_message_count():
    assert len(get_messages()) == 3