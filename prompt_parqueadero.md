# Prompt: Sistema de gestión de parqueadero

Actúa como desarrollador de software experto en Python. Tengo un diagrama de flujo de un sistema de gestión de parqueadero con las siguientes funciones:

1. **`registrar_ingreso(vehiculos)`** — Registra vehículos uno a uno hasta completar 15 ingresos o hasta que el usuario decida terminar. No se permite repetir una placa que esté activa. Retorna la lista actualizada.

2. **`validar_cupo(vehiculos, capacidad)`** — Cuenta cuántos vehículos tienen `activo=True` y determina si aún existe espacio. La capacidad máxima será de 10 vehículos simultáneos. Retorna `True` si existe cupo y `False` en caso contrario.

3. **`calcular_horas(hora_entrada, hora_salida)`** — Calcula las horas de permanencia. Si la diferencia es menor que 1, se cobra 1 hora. La salida debe ser mayor que la entrada. Retorna la cantidad de horas o -1 si los datos son inválidos.

4. **`calcular_tarifa(tipo, categoria, horas)`** — Aplica tarifa por hora: Moto $2.000, Carro $3.500, Camioneta $5.000. El personal tiene 100% de descuento y los proveedores 20% de descuento. Retorna el valor final.

5. **`registrar_salida(vehiculos, placa)`** — Busca la placa activa, solicita hora de salida, calcula permanencia y tarifa, actualiza `hora_salida`, `valor_pagado` y `activo=False`. Retorna `True` si la salida fue registrada y `False` si la placa no existe o los datos son inválidos.

6. **`generar_cierre(vehiculos)`** — Muestra total de vehículos registrados, vehículos aún activos, ingresos recaudados, promedio de horas de los vehículos que ya salieron y tipo de vehículo que más ingresó. Para hallar el tipo más frecuente debe usar contadores, ciclos y condicionales.

El arreglo `vehiculos` es una lista de diccionarios, donde cada diccionario representa un vehículo con las claves: `placa`, `tipo`, `categoria`, `hora_entrada`, `hora_salida`, `valor_pagado`, `activo`.

## Requisitos para el código

- Python limpio y ejecutable, con nombres de variables legibles y descriptivos.
- Los parámetros deben ir declarados junto al nombre de cada función.
- Documentar cada función con docstring (qué hace, parámetros, qué retorna).
- Separar el código en dos archivos: uno con todas las funciones (`funciones_parqueadero.py`) y otro (`main.py`) que las importe y contenga un menú interactivo para probarlas.
- Incluir funciones auxiliares si ayudan a evitar código repetido.
- Usar constantes (capacidad máxima, tarifas, descuentos) en vez de números mágicos dentro de las funciones.
