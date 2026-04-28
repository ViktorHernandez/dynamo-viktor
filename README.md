# dynamo-viktor — Pipeline DynamoDB

Viktor Raúl Hernández Vargas | Al03003728

## Descripción

Pipeline AWS que crea y administra una tabla DynamoDB con 50 clientes,
aplica modificaciones auditadas y exporta un reporte filtrado a S3.

## Archivos

app/crear_tabla.py    — Crea tabla DynamoDB y carga 50 registros
app/modificar.py      — Modifica atributos y registra cambios en cambios.txt
app/filtrar.py        — Filtra clientes Premium activos y genera clientes_filtrados.txt
buildspec.yml         — Pipeline CodeBuild

## Recursos AWS

Tabla DynamoDB : clientes-viktor
Bucket S3      : dynamo-viktor-2026
CodeBuild      : dynamo-viktor-build
Pipeline       : dynamo-viktor-pipeline
