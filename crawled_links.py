import re
import boto3

table = boto3.resource("dynamodb", region_name="us-east-2").Table("crawled_links")

URL_PATTERN = re.compile(r"^https?://[^\s/]+\.[^\s/]+")


def is_valid_url(url):
    return bool(URL_PATTERN.match(url))


def add_crawled(signature, url):
    """Store a crawled page. Returns False if the signature already exists."""
    if not signature or not is_valid_url(url):
        raise ValueError("need a signature and a valid http(s) url")
    try:
        table.put_item(
            Item={"signature": signature, "url": url},
            ConditionExpression="attribute_not_exists(signature)",
        )
        return True
    except table.meta.client.exceptions.ConditionalCheckFailedException:
        return False


def seen(signature):
    """True if this signature was already crawled."""
    return "Item" in table.get_item(Key={"signature": signature}, ConsistentRead=True)