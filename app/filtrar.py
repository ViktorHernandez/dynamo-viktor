import boto3
import json
from datetime import datetime, timezone

TABLA = "clientes-viktor"
REGION = "us-east-1"
OUTPUT_FILE = "clientes_filtrados.txt"

def timestamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

def filtrar_y_exportar():
    db = boto3.resource("dynamodb", region_name=REGION)
    tabla = db.Table(TABLA)

    respuesta = tabla.scan()
    todos = respuesta["Items"]

    premium_activos = [
        c for c in todos
        if c.get("segmento") == "Premium" and c.get("activo") == True
    ]
    premium_activos.sort(key=lambda x: int(x.get("saldo", 0)), reverse=True)

    lineas = []
    lineas.append("=" * 60)
    lineas.append("  REPORTE DE CLIENTES PREMIUM ACTIVOS")
    lineas.append(f"  Generado: {timestamp()}")
    lineas.append(f"  Total registros en BD: {len(todos)}")
    lineas.append(f"  Clientes Premium activos: {len(premium_activos)}")
    lineas.append("=" * 60)
    lineas.append("")

    for c in premium_activos:
        lineas.append(f"ID       : {c.get('cliente_id')}")
        lineas.append(f"Nombre   : {c.get('nombre')}")
        lineas.append(f"Ciudad   : {c.get('ciudad')}")
        lineas.append(f"Segmento : {c.get('segmento')}")
        lineas.append(f"Saldo    : ${int(c.get('saldo', 0)):,} MXN")
        lineas.append(f"Registro : {c.get('fecha_registro', 'N/A')}")
        if c.get("ultima_modificacion"):
            lineas.append(f"Modificado: {c.get('ultima_modificacion')} por {c.get('modificado_por', 'N/A')}")
        if c.get("telefono"):
            lineas.append(f"Telefono : {c.get('telefono')}")
        if c.get("email"):
            lineas.append(f"Email    : {c.get('email')}")
        lineas.append("-" * 40)

    lineas.append("")
    lineas.append(f"Fin del reporte — dynamo-viktor-2026")

    contenido = "\n".join(lineas)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(contenido)

    print(f"[OK] Exportados {len(premium_activos)} clientes premium activos a {OUTPUT_FILE}")
    return len(premium_activos)

if __name__ == "__main__":
    filtrar_y_exportar()
