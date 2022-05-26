import boto3
from botocore.exceptions import ClientError

class DynamoDBClient:
    def __init__(self, region_name='us-east-1'):
        self.client = boto3.client('dynamodb', region_name=region_name)
    
    def create_table(self, table_name, key_schema, attribute_definitions):
        return self.client.create_table(
            TableName=table_name,
            KeySchema=key_schema,
            AttributeDefinitions=attribute_definitions,
            ProvisionedThroughput={'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
        )
    
    def put_item(self, table_name, item):
        return self.client.put_item(TableName=table_name, Item=item)
    
    def get_item(self, table_name, key):
        return self.client.get_item(TableName=table_name, Key=key)
    
    def update_item(self, table_name, key, update_expression, expression_values):
        return self.client.update_item(
            TableName=table_name,
            Key=key,
            UpdateExpression=update_expression,
            ExpressionAttributeValues=expression_values
        )
    
    def delete_item(self, table_name, key):
        return self.client.delete_item(TableName=table_name, Key=key)
    
    def scan(self, table_name):
        return self.client.scan(TableName=table_name)
