import boto3
from boto3.dynamodb.conditions import Key

table = boto3.resource("dynamodb", region_name="us-east-2").Table("links_to_crawl")
QUEUE = "main"


def add_link(url, priority):
    """Add a link, or update its priority if it is already queued."""
    table.put_item(Item={"queue": QUEUE, "url": url, "priority": priority})


def take_top():
    """Return (url, priority) of the highest priority link, or None if empty."""
    items = table.query(
        IndexName="by_priority",
        KeyConditionExpression=Key("queue").eq(QUEUE),
        ScanIndexForward=False,
        Limit=1,
        ConsistentRead=True,
    )["Items"]
    if not items:
        return None
    return items[0]["url"], int(items[0]["priority"])


def reduce_priority(url, new_priority=0):
    """Push a link to the back of the queue."""
    add_link(url, new_priority)


def remove(url):
    """Delete a link once it has been crawled."""
    table.delete_item(Key={"queue": QUEUE, "url": url})