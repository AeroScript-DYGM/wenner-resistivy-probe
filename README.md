# Wenner Resistivity Probe

**Registro de resistividad en un pozo a escala**, con una ESP32 con MicroPython y una app en Python + Streamlit.

> Proyecto final · ESIME Zacatenco, IPN · Grupo 1CM11 · Diciembre 2026

---

## Introducción

¿Qué hay debajo del suelo? ¿Arena seca, arena húmeda, arcilla? Una forma de saberlo sin excavar es medir qué tan fácil pasa la corriente eléctrica por cada capa. A esa propiedad se le llama **resistividad**, y se usa en geofísica, ingeniería civil y petrolera, estudios ambientales y sistemas de puesta a tierra.

Este proyecto reproduce la idea en pequeño: una cubeta con capas de suelo, cuatro electrodos y una ESP32 que mide.

## El problema

- Los equipos comerciales de resistividad son caros y cerrados, difíciles de abrir para aprender cómo funcionan.
- En clase se ve la teoría (método de Wenner, resistividad aparente), pero pocas veces se **mide y se grafica** con datos propios.
- Sin una herramienta simple, interpretar las lecturas por capa se vuelve tedioso.

## La solución

Un sistema pequeño, entendible y de bajo costo:

1. **Hardware:** cubeta con capas, electrodos **A, M, N, B** separados 5 cm y una resistencia shunt de 1 kΩ.
2. **Firmware (MicroPython):** la ESP32 inyecta corriente, mide los voltajes y manda por USB una línea por lectura: `profundidad,v_mn,v_shunt`.
3. **Aplicación (Python mas Streamlit):** lee las lecturas, calcula la resistividad con la fórmula de Wenner **ρ = 2πaV/I**, clasifica cada capa y la muestra en **tres gráficas**:
   - Registro del pozo (resistividad vs. profundidad)
   - Voltaje M-N vs. corriente
   - Resistividad promedio por capa

El código está hecho con programación orientada a objetos (herencia `Medicion → Resistividad → Capa`) y solo usa **Streamlit y matplotlib**.


> Debajo de nuestros pies hay capas de arena, arcilla y agua, y no siempre podemos excavar para verlas. Pero cada capa deja pasar la corriente de forma distinta. Construimos un **pozo a escala**: metemos cuatro electrodos en el suelo, la ESP32 mide cuánta resistencia encuentra la corriente y nuestra app en Python lo convierte en resistividad, identifica el tipo de capa y lo dibuja en gráficas claras. Es un modelo didáctico, barato y abierto: la misma idea que usan la industria petrolera y la ingeniería civil para "ver" el subsuelo, pero lo suficientemente simple para entenderla, replicarla y mejorarla.

## Cómo correrlo

```bash
cd python
python -m pip install streamlit matplotlib
python -m streamlit run main.py
```

- Usuario: `equipo` · Contraseña: `pozo2026` *(cámbialas en `ui/password.py`)*.
- En **Capturar** puedes subir un TXT, pegar lecturas o usar datos simulados.
- Con el **Dev Container** (`.devcontainer/`) el entorno se arma solo en VS Code o Codespaces.

## Estructura

```
wenner-resistivity-probe/
├── .devcontainer/   # entorno reproducible
├── firmware/        # MicroPython para la ESP32
├── hardware/        # materiales y conexiones
├── python/          # app Streamlit (models, services, ui)
└── docs/            # diagramas y documentación
```

## Estado y alcance

- Los datos simulados **no son mediciones reales**.
- La lectura directa por serial (`pyserial`) está preparada, pero hoy se usa el TXT con las lecturas.
- Es un modelo didáctico: los límites de clasificación de arena seca, húmeda, arcilla. hay que **calibrarlos** con mediciones propias.

## Autores

| Autor | Semblanza |
|---|---|
| **Darick Yael González Mellado**  | Estudiante de Ingeniería en Comunicaciones y Electrónica (ESIME Zacatenco, IPN) |
| **Jair Alejandro Gomez Garcia**  | Estudiante de Ingeniería en Comunicaciones y Electrónica (ESIME Zacatenco, IPN) |


---

