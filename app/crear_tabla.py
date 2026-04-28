import boto3
import json
from datetime import datetime, timezone

TABLA = "clientes-viktor"
REGION = "us-east-1"

def get_client():
    return boto3.resource("dynamodb", region_name=REGION)

def crear_tabla():
    db = get_client()
    try:
        tabla = db.create_table(
            TableName=TABLA,
            KeySchema=[{"AttributeName": "cliente_id", "KeyType": "HASH"}],
            AttributeDefinitions=[{"AttributeName": "cliente_id", "AttributeType": "S"}],
            BillingMode="PAY_PER_REQUEST"
        )
        tabla.wait_until_exists()
        print(f"[OK] Tabla '{TABLA}' creada")
    except db.meta.client.exceptions.ResourceInUseException:
        print(f"[INFO] Tabla '{TABLA}' ya existe")

def cargar_datos():
    db = get_client()
    tabla = db.Table(TABLA)

    clientes = [
        {"cliente_id": "C001", "nombre": "Ana García", "ciudad": "Monterrey", "segmento": "Premium", "saldo": 85000, "activo": True, "fecha_registro": "2023-01-15"},
        {"cliente_id": "C002", "nombre": "Carlos López", "ciudad": "CDMX", "segmento": "Estándar", "saldo": 32000, "activo": True, "fecha_registro": "2023-02-10"},
        {"cliente_id": "C003", "nombre": "María Hernández", "ciudad": "Guadalajara", "segmento": "Premium", "saldo": 120000, "activo": True, "fecha_registro": "2023-01-20"},
        {"cliente_id": "C004", "nombre": "José Martínez", "ciudad": "Monterrey", "segmento": "Básico", "saldo": 15000, "activo": False, "fecha_registro": "2023-03-05"},
        {"cliente_id": "C005", "nombre": "Laura Rodríguez", "ciudad": "CDMX", "segmento": "Premium", "saldo": 95000, "activo": True, "fecha_registro": "2023-01-28"},
        {"cliente_id": "C006", "nombre": "Pedro Sánchez", "ciudad": "Tijuana", "segmento": "Estándar", "saldo": 47000, "activo": True, "fecha_registro": "2023-04-12"},
        {"cliente_id": "C007", "nombre": "Sofia Torres", "ciudad": "Monterrey", "segmento": "Básico", "saldo": 12000, "activo": True, "fecha_registro": "2023-05-01"},
        {"cliente_id": "C008", "nombre": "Diego Ramírez", "ciudad": "Guadalajara", "segmento": "Premium", "saldo": 78000, "activo": True, "fecha_registro": "2023-02-14"},
        {"cliente_id": "C009", "nombre": "Valentina Cruz", "ciudad": "CDMX", "segmento": "Estándar", "saldo": 55000, "activo": True, "fecha_registro": "2023-03-22"},
        {"cliente_id": "C010", "nombre": "Miguel Flores", "ciudad": "Monterrey", "segmento": "Básico", "saldo": 9000, "activo": False, "fecha_registro": "2023-06-08"},
        {"cliente_id": "C011", "nombre": "Isabella Morales", "ciudad": "Guadalajara", "segmento": "Estándar", "saldo": 39000, "activo": True, "fecha_registro": "2023-04-18"},
        {"cliente_id": "C012", "nombre": "Andrés Jiménez", "ciudad": "CDMX", "segmento": "Premium", "saldo": 110000, "activo": True, "fecha_registro": "2023-01-30"},
        {"cliente_id": "C013", "nombre": "Camila Reyes", "ciudad": "Monterrey", "segmento": "Estándar", "saldo": 43000, "activo": True, "fecha_registro": "2023-05-15"},
        {"cliente_id": "C014", "nombre": "Fernando Castro", "ciudad": "Tijuana", "segmento": "Premium", "saldo": 88000, "activo": True, "fecha_registro": "2023-02-28"},
        {"cliente_id": "C015", "nombre": "Daniela Vargas", "ciudad": "Guadalajara", "segmento": "Básico", "saldo": 18000, "activo": True, "fecha_registro": "2023-06-20"},
        {"cliente_id": "C016", "nombre": "Roberto Mendoza", "ciudad": "CDMX", "segmento": "Premium", "saldo": 135000, "activo": True, "fecha_registro": "2023-01-10"},
        {"cliente_id": "C017", "nombre": "Patricia Ríos", "ciudad": "Monterrey", "segmento": "Estándar", "saldo": 61000, "activo": True, "fecha_registro": "2023-03-14"},
        {"cliente_id": "C018", "nombre": "Alejandro Núñez", "ciudad": "Guadalajara", "segmento": "Básico", "saldo": 7500, "activo": False, "fecha_registro": "2023-07-02"},
        {"cliente_id": "C019", "nombre": "Gabriela Ortiz", "ciudad": "CDMX", "segmento": "Premium", "saldo": 92000, "activo": True, "fecha_registro": "2023-02-05"},
        {"cliente_id": "C020", "nombre": "Luis Peña", "ciudad": "Tijuana", "segmento": "Estándar", "saldo": 36000, "activo": True, "fecha_registro": "2023-04-25"},
        {"cliente_id": "C021", "nombre": "Mariana Aguilar", "ciudad": "Monterrey", "segmento": "Premium", "saldo": 104000, "activo": True, "fecha_registro": "2023-03-08"},
        {"cliente_id": "C022", "nombre": "Eduardo Romero", "ciudad": "CDMX", "segmento": "Básico", "saldo": 11000, "activo": True, "fecha_registro": "2023-05-20"},
        {"cliente_id": "C023", "nombre": "Natalia Guzmán", "ciudad": "Guadalajara", "segmento": "Estándar", "saldo": 52000, "activo": True, "fecha_registro": "2023-06-01"},
        {"cliente_id": "C024", "nombre": "Ricardo Medina", "ciudad": "CDMX", "segmento": "Premium", "saldo": 98000, "activo": True, "fecha_registro": "2023-01-22"},
        {"cliente_id": "C025", "nombre": "Verónica Silva", "ciudad": "Monterrey", "segmento": "Estándar", "saldo": 44000, "activo": False, "fecha_registro": "2023-07-10"},
        {"cliente_id": "C026", "nombre": "Hugo Delgado", "ciudad": "Tijuana", "segmento": "Básico", "saldo": 16000, "activo": True, "fecha_registro": "2023-04-30"},
        {"cliente_id": "C027", "nombre": "Adriana Vega", "ciudad": "Guadalajara", "segmento": "Premium", "saldo": 115000, "activo": True, "fecha_registro": "2023-02-18"},
        {"cliente_id": "C028", "nombre": "Jorge Herrera", "ciudad": "CDMX", "segmento": "Estándar", "saldo": 68000, "activo": True, "fecha_registro": "2023-03-30"},
        {"cliente_id": "C029", "nombre": "Lucía Fuentes", "ciudad": "Monterrey", "segmento": "Básico", "saldo": 8500, "activo": True, "fecha_registro": "2023-06-15"},
        {"cliente_id": "C030", "nombre": "Manuel Espinoza", "ciudad": "Guadalajara", "segmento": "Premium", "saldo": 125000, "activo": True, "fecha_registro": "2023-01-05"},
        {"cliente_id": "C031", "nombre": "Rosa Guerrero", "ciudad": "CDMX", "segmento": "Estándar", "saldo": 41000, "activo": True, "fecha_registro": "2023-05-08"},
        {"cliente_id": "C032", "nombre": "Arturo Molina", "ciudad": "Tijuana", "segmento": "Básico", "saldo": 13500, "activo": False, "fecha_registro": "2023-07-18"},
        {"cliente_id": "C033", "nombre": "Claudia Ramos", "ciudad": "Monterrey", "segmento": "Premium", "saldo": 87000, "activo": True, "fecha_registro": "2023-02-22"},
        {"cliente_id": "C034", "nombre": "Sergio Castillo", "ciudad": "Guadalajara", "segmento": "Estándar", "saldo": 57000, "activo": True, "fecha_registro": "2023-04-05"},
        {"cliente_id": "C035", "nombre": "Elena Pacheco", "ciudad": "CDMX", "segmento": "Básico", "saldo": 10500, "activo": True, "fecha_registro": "2023-06-25"},
        {"cliente_id": "C036", "nombre": "Raúl Soto", "ciudad": "Monterrey", "segmento": "Premium", "saldo": 142000, "activo": True, "fecha_registro": "2023-01-18"},
        {"cliente_id": "C037", "nombre": "Mónica Ibarra", "ciudad": "Tijuana", "segmento": "Estándar", "saldo": 49000, "activo": True, "fecha_registro": "2023-03-18"},
        {"cliente_id": "C038", "nombre": "Pablo Cervantes", "ciudad": "Guadalajara", "segmento": "Básico", "saldo": 6000, "activo": False, "fecha_registro": "2023-07-25"},
        {"cliente_id": "C039", "nombre": "Sandra Quiroz", "ciudad": "CDMX", "segmento": "Premium", "saldo": 108000, "activo": True, "fecha_registro": "2023-02-08"},
        {"cliente_id": "C040", "nombre": "Enrique Lara", "ciudad": "Monterrey", "segmento": "Estándar", "saldo": 35000, "activo": True, "fecha_registro": "2023-05-28"},
        {"cliente_id": "C041", "nombre": "Beatriz Montes", "ciudad": "Guadalajara", "segmento": "Básico", "saldo": 14000, "activo": True, "fecha_registro": "2023-06-10"},
        {"cliente_id": "C042", "nombre": "Javier Acosta", "ciudad": "CDMX", "segmento": "Premium", "saldo": 96000, "activo": True, "fecha_registro": "2023-01-25"},
        {"cliente_id": "C043", "nombre": "Teresa Campos", "ciudad": "Tijuana", "segmento": "Estándar", "saldo": 63000, "activo": True, "fecha_registro": "2023-04-08"},
        {"cliente_id": "C044", "nombre": "Óscar Paredes", "ciudad": "Monterrey", "segmento": "Básico", "saldo": 9500, "activo": False, "fecha_registro": "2023-08-01"},
        {"cliente_id": "C045", "nombre": "Irene Domínguez", "ciudad": "Guadalajara", "segmento": "Premium", "saldo": 118000, "activo": True, "fecha_registro": "2023-02-12"},
        {"cliente_id": "C046", "nombre": "Tomás Alvarado", "ciudad": "CDMX", "segmento": "Estándar", "saldo": 46000, "activo": True, "fecha_registro": "2023-05-05"},
        {"cliente_id": "C047", "nombre": "Silvia Robles", "ciudad": "Monterrey", "segmento": "Básico", "saldo": 17000, "activo": True, "fecha_registro": "2023-06-30"},
        {"cliente_id": "C048", "nombre": "César Miranda", "ciudad": "Tijuana", "segmento": "Premium", "saldo": 102000, "activo": True, "fecha_registro": "2023-01-12"},
        {"cliente_id": "C049", "nombre": "Norma Villanueva", "ciudad": "Guadalajara", "segmento": "Estándar", "saldo": 38000, "activo": True, "fecha_registro": "2023-04-15"},
        {"cliente_id": "C050", "nombre": "Felipe Contreras", "ciudad": "CDMX", "segmento": "Básico", "saldo": 11500, "activo": False, "fecha_registro": "2023-08-05"},
    ]

    with tabla.batch_writer() as batch:
        for c in clientes:
            batch.put_item(Item=c)
    print(f"[OK] {len(clientes)} clientes cargados en DynamoDB")

if __name__ == "__main__":
    crear_tabla()
    cargar_datos()
