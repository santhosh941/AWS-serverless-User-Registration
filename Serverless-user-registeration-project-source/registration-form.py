import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('registration-table')

def lambda_handler(event, context):
    # Parse the request body if it's a JSON string
    try:
        if isinstance(event, str):
            event = json.loads(event)
        elif 'body' in event:
            event = json.loads(event['body'])
    except Exception as e:
        return {
            'statusCode': 400,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({'message': 'Invalid request body'})
        }

    # Validate input data
    required_fields = [
        'email', 'first_name', 'last_name', 'class_apply', 'dob', 
        'parent_first_name', 'parent_last_name', 'address', 'city', 
        'region', 'postal_code', 'country', 'phone', 'signature'
    ]
    for field in required_fields:
        if field not in event:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({'message': f'Missing required field: {field}'})
            }

    # Create new item in DynamoDB table
    try:
        response = table.put_item(
            Item={
                'email': event['email'],
                'first_name': event['first_name'],
                'last_name': event['last_name'],
                'class_apply': event['class_apply'],
                'dob': event['dob'],
                'parent_first_name': event['parent_first_name'],
                'parent_last_name': event['parent_last_name'],
                'address': event['address'],
                'address2': event.get('address2', ''),  # Optional field
                'city': event['city'],
                'region': event['region'],
                'postal_code': event['postal_code'],
                'country': event['country'],
                'phone': event['phone'],
                'signature': event['signature']
            }
        )
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({'message': 'Failed to register user', 'error': str(e)})
        }

    # Return response
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps({'message': 'Registration successful'})
    }
