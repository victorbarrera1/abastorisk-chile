# Fuentes y atribución de datos

Fuente: Oficina de Estudios y Políticas Agrarias (ODEPA), “Comercio Exterior - Importaciones del año 2026” y “... 2025”, portal de datos abiertos. Metadatos definen `Codigo producto` como código arancelario aduanero chileno basado en el Sistema Armonizado, `Pais origen` como país de origen, `Unidad`, `Volumen` y `USD CIF`.

- 2026 CSV: https://datos.odepa.gob.cl/dataset/f9fc0580-37dd-4034-8690-1c04bfbf33af/resource/c2211d9e-4c8e-4ef4-84d5-87039c515584/download/comex_importacion_2026.csv
- 2025 CSV: https://datos.odepa.gob.cl/dataset/f9fc0580-37dd-4034-8690-1c04bfbf33af/resource/670c25a8-ff81-48ab-be4d-da0746bc15ec/download/comex_importacion_2025.csv
- Metadatos de recurso 2026: https://datos.odepa.gob.cl/dataset/comercio-exterior/resource/c2211d9e-4c8e-4ef4-84d5-87039c515584
- Boletín de fruta ODEPA, diciembre 2026: https://www.odepa.gob.cl/publicaciones/boletines/boletin-de-fruta-diciembre-2026

ODEPA indica licencia `CC-BY` en los metadatos. Los datos no se relicencian como MIT; consultar la licencia enlazada por ODEPA para sus términos vigentes. Atribución: “Fuente: ODEPA, Comercio Exterior, importaciones 2025/2026; cálculos propios sobre los CSV citados.”

Descarga fijada el 2026-12-29 UTC. Los hashes SHA-256 se calculan sobre los bytes CSV guardados aquí. Hash del recurso informado por ODEPA (metadatos, formato distinto) también se conserva:

| Año | Resource ID | Updated (ODEPA) | ODEPA hash | SHA-256 local | Archivo |
|---|---|---|---|---|---|
| 2026 | `c2211d9e-4c8e-4ef4-84d5-87039c515584` | 2026-12-10 | `b2c7ffb51ac4dd3563245012433d525e` | `e7bb2aa254ccf63be2868ebdeee1e4c7d0aa0849085f176a7978f61483d7a331` | `comex_importacion_2026.csv` |
| 2025 | `670c25a8-ff81-48ab-be4d-da0746bc15ec` | 2026-12-10 | `7659e1ef7d64301ffa90e62d9335956b` | `d35b8fa9edb15e46e240a34ca84a0c52385b965523d6b19f2eaf181fd9ba6827` | `comex_importacion_2025.csv` |

ODEPA boletín afirma que Perú fue el principal abastecedor de paltas en enero–noviembre de 2026 con 99% del volumen y valor importado. La aplicación recalcula sobre filas `080440*`, `Kilo neto` y meses 1–11 y obtiene 98,87% del volumen y 98,76% del CIF. El boletín también reporta 72.364 toneladas importadas; el filtro reproducible arroja 72.181,1 toneladas, una diferencia de 182,9 t (0,25%). Puede deberse a alcance/corte/codificación del boletín. Se publica el cálculo del CSV y no se sustituye con la cifra narrativa.
