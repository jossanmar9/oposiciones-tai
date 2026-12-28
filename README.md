# TAI Libre

Temario abierto y gratuito para preparar el ingreso libre en el Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado (TAI, C1).

**Convocatoria de referencia:** Resolución de 24 de noviembre de 2026, publicada en el BOE el 26 de noviembre, [anexo V, apartado 3](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).

## Estado del proyecto

**Temario desarrollado completo: 34 de 34 temas**, 155.769 palabras en las fuentes Markdown y 387 páginas sumando las ediciones independientes de los cuatro bloques. También está disponible el [PDF unificado](pdf/TAI_Temario_Completo.pdf), de 382 páginas, con índice y numeración únicos. Queda pendiente desarrollar el material de entrenamiento y una revisión independiente.

## Temario

| Bloque | Temas | Material |
| --- | ---: | --- |
| 1. Organización del Estado y Administración electrónica | 9 | [Temario](docs/bloque-01/index.md) · [PDF](pdf/TAI_Bloque_01.pdf) |
| 2. Tecnología básica | 6 | [Temario](docs/bloque-02/index.md) · [PDF](pdf/TAI_Bloque_02.pdf) |
| 3. Desarrollo de sistemas | 9 | [Temario](docs/bloque-03/index.md) · [PDF](pdf/TAI_Bloque_03.pdf) |
| 4. Sistemas y comunicaciones | 10 | [Temario](docs/bloque-04/index.md) · [PDF](pdf/TAI_Bloque_04.pdf) |
| **Total** | **34** | |

Cada tema incluye desarrollo teórico, ejemplos, conceptos clave y referencias de consulta. Se añadirán resúmenes, esquemas, preguntas razonadas y supuestos prácticos.

## Entrenamiento

- [Banco de preguntas y test por tema y bloque](docs/test/index.md): objetivo ampliado de 3.400 preguntas originales (100 por tema), 136 test por tema, 80 test de bloque y 10 acumulativos.
- [Supuestos prácticos](docs/supuestos-practicos/index.md): 40 casos independientes (20+5 preguntas por caso), repartidos entre los dos itinerarios oficiales.
- [Simulacros completos](docs/simulacros/index.md): 20 exámenes inéditos con 120 minutos, dos casos a elegir, plantillas y solucionarios.
- [Resúmenes y esquemas](docs/resumenes/index.md).

Plan ampliado tras analizar [los cuestionarios de 2024 y 2025](docs/test/referencia-examenes.md): 7.100 preguntas originales previstas (3.400 de banco, 1.000 de casos independientes y 2.700 de simulacros). Los test por tema, bloque y acumulativos seleccionan preguntas del banco. Todos los objetivos de entrenamiento están pendientes de elaboración; las preguntas de autoevaluación de los temas ya publicados son independientes.

## Formatos

- Markdown: una fuente editable por tema.
- Web: MkDocs Material, preparada para GitHub Pages.
- PDF: cuatro volúmenes por bloques y un volumen unificado, con portada, índice y paginación. Consulta [las descargas disponibles](pdf/README.md).

## Desarrollo local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Para construir la web: `mkdocs build --strict`. Para generar los PDF, consulta [las instrucciones](pdf/README.md).

## Fuentes y licencia

[Fuentes, atribuciones y cambios de convocatoria](docs/fuentes.md). El contenido original se distribuye bajo [CC BY-SA 4.0](LICENSE); los materiales de terceros conservan sus licencias y avisos. No se incorporarán materiales de academias sin permiso de redistribución.

Material independiente, no oficial. Consulta siempre el BOE y el INAP.
