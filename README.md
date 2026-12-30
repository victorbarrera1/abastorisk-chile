# AbastoRisk Chile

## Español

Stress test reproducible de concentración por país de origen para importaciones chilenas. La vista inicial usa paltas frescas o secas (códigos arancelarios chilenos `080440*`), enero–noviembre de 2026, en kilos netos. Compara volumen homogéneo y valor CIF por separado.

**Hallazgo de la instantánea fijada:** Perú aporta 98,87% del volumen de palta importada y 98,76% del CIF en ene–nov 2026; HHI por volumen 9.775 (escala 0–10.000). Ante una pérdida hipotética del 10% del volumen peruano observado, se quitarían 7.136 toneladas de las importaciones observadas y quedarían 65.045 toneladas. El cálculo no modela sustitución, precios ni consumo.

### Quickstart

Requiere Python 3.10+; no usa dependencias externas.

```sh
python -m abastorisk --year 2026 --hs-prefix 080440 --through-month 11
python -m abastorisk --year 2026 --hs-prefix 080440 --through-month 11 --loss 0.10
python -m abastorisk serve --host 0.0.0.0 --port 3000
```

Abre `http://localhost:3000`. JSON API: `GET /api/analysis?year=2026&hs_prefix=080440&through_month=11&loss=10`. Para 10%, `loss=10` se expresa en puntos porcentuales.

### Método y límites

- Se agregan registros por `Pais origen` tras filtrar los códigos exactos que comienzan con el prefijo HS configurado, meses 1…N y unidad `Kilo neto`. Para CIF se aplica el mismo filtro y denominador de registros.
- HHI = suma de las participaciones al cuadrado × 10.000. Se informa por volumen y CIF.
- El stress test elimina la fracción indicada del volumen del principal origen en la base observada. No redistribuye demanda a otros orígenes ni estima escasez real.
- 2025 es una composición histórica observada ene–nov, ofrecida como referencia de escenario, no como forecast ni capacidad disponible.
- La base ODEPA no mide consumo nacional, producción disponible, inventario, contratos ni capacidad de sustitución. Origen aduanero no equivale necesariamente a productor.
- Códigos incluidos son explícitos en la respuesta API. El resultado de importación no se debe interpretar como participación del mercado chileno total.

### Datos fijados

### Reconciliación del boletín

El boletín ODEPA de diciembre de 2026 informa 72.364 t importadas entre enero y noviembre. El filtro reproducible de este proyecto (`080440*`, `Kilo neto`, meses 1–11) suma 72.181,1 t, 182,9 t (0,25%) menos. Se conserva y muestra la diferencia; las fuentes no permiten determinar aquí si proviene de alcance, corte o codificación. Para las mismas filas, el cálculo da Perú con 98,87% del volumen, 98,76% del CIF y HHI de volumen 9.775,34.

Archivos originales incluidos en `data/`; sus hashes SHA-256, URL, fecha del snapshot y metadatos de ODEPA están en `data/SOURCES.md`. El CSV 2026 trae los registros hasta noviembre en esta instantánea y declara actualización ODEPA del 10-12-2026. Se conserva también el archivo 2025 para comparación histórica. La app funciona sin red.

### Pruebas y demo

```sh
python -m unittest discover -s tests -v
```

La captura está en `artifacts/demo.png`. El borrador privado de LinkedIn se entrega aparte del ZIP del proyecto.

## English

AbastoRisk Chile is a reproducible concentration stress test for Chilean food imports by origin. The default view covers fresh or dried avocados (`080440*` Chilean tariff codes), January–November 2026, in net kilograms. It reports physical volume and CIF value separately.

**Pinned snapshot finding:** Peru accounts for 98.87% of avocado import volume and 98.76% of CIF value in Jan–Nov 2026; volume HHI is 9,775 (0–10,000 scale). A hypothetical 10% loss of observed Peru-origin volume removes 7,136 tonnes from observed imports, leaving 65,045 tonnes. This does not model substitution, prices, or consumption.

Run the CLI or local API with the commands above. The API is `GET /api/analysis`; tests are deterministic with `python -m unittest discover -s tests -v`.

See the Spanish method section and `data/SOURCES.md` for scope, hashes, attribution, and data licensing. The 2025 comparison is a historical observed composition, not a forecast or estimate of available substitute capacity. A private LinkedIn draft is delivered separately from the project ZIP.
