import time
import json

def handle_api(event, table):
    try:
        query = event.get("queryStringParameters") or {}
        nombre = query.get("nombre", "Desconocido")
        id_item = int(time.time())

        table.put_item(Item={"id": id_item, "nombre_usuario": nombre})
        return {
            "statusCode": 200,
            "headers":{
                "Access-Control-Allow-Headers": "Content-Type",
                "Access-Control-Allow-Origin": "*", # Permite que Angular lea la respuesta
                "Access-Control-Allow-Methods": "GET,OPTIONS",
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "mensaje": f"Hola {nombre}, guardado en Dynamo con ID {id_item}",
                "id": id_item,
                "status": "success"
                })
        }
    except Exception as e:
        print(f"Error API: {str(e)}")
        return {"statusCode": 500, "body": str(e)}