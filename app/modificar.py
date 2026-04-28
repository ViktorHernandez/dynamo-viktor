import boto3
import json
from datetime import datetime, timezone

TABLA = "clientes-viktor"
REGION = "us-east-1"
LOG_FILE = "cambios.txt"

def timestamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

def modificar_cliente(cliente_id, atributos, usuario):
    db = boto3.resource("dynamodb", region_name=REGION)
    tabla = db.Table(TABLA)

    expressions = []
    values = {}
    names = {}
    for i, (key, val) in enumerate(atributos.items()):
        placeholder = f"#a{i}"
        value_key = f":v{i}"
        expressions.append(f"{placeholder} = {value_key}")
        names[placeholder] = key
        values[value_key] = val

    ts = timestamp()
    expressions.append("#ts = :ts")
    expressions.append("#usr = :usr")
    names["#ts"] = "ultima_modificacion"
    names["#usr"] = "modificado_por"
    values[":ts"] = ts
    values[":usr"] = usuario

    tabla.update_item(
        Key={"cliente_id": cliente_id},
        UpdateExpression="SET " + ", ".join(expressions),
        ExpressionAttributeNames=names,
        ExpressionAttributeValues=values
    )

    linea = (
        f"\n{'='*60}\n"
        f"MODIFICACION REGISTRADA\n"
        f"Fecha y hora  : {ts}\n"
        f"Cliente ID    : {cliente_id}\n"
        f"Usuario       : {usuario}\n"
        f"Cambios       :\n"
    )
    for k, v in atributos.items():
        linea += f"  - {k}: {v}\n"
    linea += f"{'='*60}\n"

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(linea)

    print(f"[OK] Cliente {cliente_id} modificado por {usuario}")
    print(linea)

if __name__ == "__main__":
    modificar_cliente(
        "C001",
        {"saldo": 95000, "segmento": "Premium", "telefono": "81-1234-5678"},
        "ViktorHernandez"
    )
    modificar_cliente(
        "C010",
        {"activo": True, "saldo": 22000, "email": "mflores@empresa.mx"},
        "ViktorHernandez"
    )
    print(f"[OK] Modificaciones registradas en {LOG_FILE}")
