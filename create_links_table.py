import boto3

dynamodb = boto3.client("dynamodb", region_name="us-east-2")

dynamodb.create_table(
    TableName="links_to_crawl",
    AttributeDefinitions=[
        {"AttributeName": "queue", "AttributeType": "S"},
        {"AttributeName": "url", "AttributeType": "S"},
        {"AttributeName": "priority", "AttributeType": "N"},
    ],
    KeySchema=[
        {"AttributeName": "queue", "KeyType": "HASH"},
        {"AttributeName": "url", "KeyType": "RANGE"},
    ],
    LocalSecondaryIndexes=[{
        "IndexName": "by_priority",
        "KeySchema": [
            {"AttributeName": "queue", "KeyType": "HASH"},
            {"AttributeName": "priority", "KeyType": "RANGE"},
        ],
        "Projection": {"ProjectionType": "ALL"},
    }],
    BillingMode="PAY_PER_REQUEST",
)

dynamodb.get_waiter("table_exists").wait(TableName="links_to_crawl")
print("links_to_crawl is ready.")