import json
import boto3 

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("visitorCounter")

def lambda_handler(event,context):
    response = table.update_item(
        Key={"id" : "website"},
        UpdateExpression="ADD visitor_count :increment ",
        ExpressionAttributeValues={":increment" : 1},
        ReturnValues="UPDATED_NEW",
    )
    count= int(response["Attributes"]["visitor_count"])

    return{
            "statusCode" : 200,
            "body": json.dumps({"visitor_count": count})
    }