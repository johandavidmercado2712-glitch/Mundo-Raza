import json
import boto3
from src.handlers.api_handler import handle_api
from src.handlers.s3_handler import handle_s3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("RegistroVisitas")

def lambda_handler(event, context):
    if 'Records' in event and 's3' in event['Records'][0]:
        return handle_s3(event, table)
    else:
        return handle_api(event, table)