# dynamodb

AWS DynamoDB client wrapper for Python.

## Installation

```bash
pip install boto3
```

## Usage

```python
from dynamo import DynamoDBClient

client = DynamoDBClient(region_name='us-east-1')
client.put_item('users', {'id': {'S': '1'}, 'name': {'S': 'John'}})
```

## License

MIT
