import uuid
import pytest
from boto3.dynamodb.conditions import Key
import links_to_crawl
from links_to_crawl import add_link, take_top, reduce_priority, remove


@pytest.fixture(autouse=True)
def fresh_queue(monkeypatch):
    name = "test-" + uuid.uuid4().hex
    monkeypatch.setattr(links_to_crawl, "QUEUE", name)
    yield
    items = links_to_crawl.table.query(KeyConditionExpression=Key("queue").eq(name))["Items"]
    for item in items:
        links_to_crawl.table.delete_item(Key={"queue": name, "url": item["url"]})


def test_empty_queue_returns_none():
    assert take_top() is None


def test_take_top_returns_highest_priority():
    add_link("https://a.com", 40)
    add_link("https://b.com", 90)
    add_link("https://c.com", 75)
    assert take_top() == ("https://b.com", 90)


def test_reduce_priority_moves_link_back():
    add_link("https://a.com", 90)
    add_link("https://b.com", 75)
    reduce_priority("https://a.com")
    assert take_top() == ("https://b.com", 75)


def test_remove_deletes_link():
    add_link("https://a.com", 90)
    remove("https://a.com")
    assert take_top() is None


def test_same_url_twice_keeps_one_entry():
    add_link("https://a.com", 10)
    add_link("https://a.com", 50)
    assert take_top() == ("https://a.com", 50)