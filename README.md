# gdynia-thermal-database

Proyecto para construir una base geoespacial/documentada de Gdynia (2021) desde Naloty, budynki.geojson, distritos y fuentes externas.

**Fase 1:** inventario, metadatos, limpieza geométrica e integración base. **Sin modelado ML todavía**.

## Flujo recomendado
Ejecutar en orden `scripts/00` a `scripts/16`.

## Advertencias
- No se calcula RTII todavía.
- Colores del visor no equivalen automáticamente a temperatura física.
- `.3mxb` es formato propietario.
- `budynki.geojson` se trata como `thermal_viewer_structures`, no catastro oficial.
- Documentar `source_year` en todas las fuentes externas.

## Próximos pasos
Extracción térmica si posible, geocodificación, enlace CHEB y modelado futuro.
