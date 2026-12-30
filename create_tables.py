import boto3

dynamodb = boto3.client("dynamodb", region_name="us-east-2")

dynamodb.create_table(
    TableName="crawled_links",
    AttributeDefinitions=[{"AttributeName": "signature", "AttributeType": "S"}],
    KeySchema=[{"AttributeName": "signature", "KeyType": "HASH"}],
    BillingMode="PAY_PER_REQUEST",
)

dynamodb.get_waiter("table_exists").wait(TableName="crawled_links")
print("crawled_links is ready.")