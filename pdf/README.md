# Edición en PDF

| Volumen | Estado |
| --- | --- |
| [TAI_Bloque_01.pdf](TAI_Bloque_01.pdf) | Disponible: 114 páginas, 9 temas (tercera edición ampliada) |
| [TAI_Bloque_02.pdf](TAI_Bloque_02.pdf) | Disponible: 81 páginas, 6 temas (segunda edición ampliada) |
| [TAI_Bloque_03.pdf](TAI_Bloque_03.pdf) | Disponible: 103 páginas, 9 temas |
| TAI_Bloque_04.pdf | Pendiente |
| TAI_Temario_Completo.pdf | Pendiente |

## Material de práctica previsto

- Test por tema y test mixtos por bloque, con soluciones separadas.
- Supuestos prácticos por itinerario, con solucionarios.
- Simulacros completos, hojas de respuesta y corrección.

Los PDF de práctica estarán separados del temario para poder imprimir los cuestionarios sin las soluciones.

## Generación local

En Debian/Ubuntu o Linux Mint, instala fuentes DejaVu Sans y ReportLab:

```bash
sudo apt install fonts-dejavu-core
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 scripts/build_pdf.py --bloque 1
```

La opción `--bloque 1` genera el bloque de forma independiente. Cuando estén desarrollados los 34 temas, ejecuta `python3 scripts/build_pdf.py` para compilar los cinco volúmenes. La fuente de cada capítulo es Markdown; los PDF incluyen portada, índice navegable por capítulos y apartados, marcadores, texto justificado y paginación.
