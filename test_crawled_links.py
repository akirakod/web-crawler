import uuid
import pytest
from crawled_links import is_valid_url, add_crawled, seen, table


# URL checks (no AWS needed)

def test_valid_url():
    assert is_valid_url("https://example.com")
    assert is_valid_url("http://example.com/page")


def test_invalid_url():
    assert not is_valid_url("not-a-url")
    assert not is_valid_url("ftp://example.com")
    assert not is_valid_url("https://")


# Table checks (use the real DynamoDB table)

@pytest.fixture
def signature():
    sig = "test-" + uuid.uuid4().hex
    yield sig
    table.delete_item(Key={"signature": sig})


def test_new_page_is_added(signature):
    assert add_crawled(signature, "https://example.com") is True


def test_duplicate_is_refused(signature):
    add_crawled(signature, "https://example.com")
    assert add_crawled(signature, "https://other.com") is False


def test_seen(signature):
    assert seen(signature) is False
    add_crawled(signature, "https://example.com")
    assert seen(signature) is True


def test_bad_url_is_rejected(signature):
    with pytest.raises(ValueError):
        add_crawled(signature, "not-a-url")