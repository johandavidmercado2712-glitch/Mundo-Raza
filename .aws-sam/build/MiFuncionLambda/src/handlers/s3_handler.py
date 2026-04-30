import time
import urllib.parse

def handle_s3(event, table):
    try:
        bucket = event["Records"][0]["s3"]["bucket"]["name"]
        archivo = urllib.parse.unquote_plus(event["Records"][0]["s3"]["object"]["key"])

        id_log = int(time.time())
        table.put_item(
            Item={
                "id": id_log,
                "nombre_usuario": f"S3_SYSTEM_{bucket}",
                "tipo_archivo": archivo,
                "tipo": "EVENTO_S3"
            }
        )

        print(f">>>>> ARCHIVO DETECTADO EN S3: {archivo}")
        return {"statusCode": 200, "body": "S3 procesado"}
    except Exception as e:
        print(f"Error S3: {str(e)}")
        return {"statusCode": 500, "body": str(e)}