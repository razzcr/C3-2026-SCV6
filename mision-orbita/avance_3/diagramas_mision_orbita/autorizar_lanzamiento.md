---
title: autorizar_lanzamiento
---
```mermaid
flowchart TD
    Inicio["Inicio: autorizar_lanzamiento(disponibles, requeridos)"]
    P1["autorizado = True"]
    P2["i = 0"]
    D1{"i < len(RECURSOS)?"}
    D2{"disponibles[i] < requeridos[i]?"}
    P3["autorizado = False"]
    P4["i = i + 1"]
    P4b["i = i + 1"]
    D3{"autorizado?"}
    M1["Mostrar: 'Lanzamiento autorizado.'"]
    M2["Mostrar: 'Lanzamiento no autorizado. La misión debe ser revisada.'"]
    Fin["Fin: retorna autorizado"]

    Inicio --> P1 --> P2 --> D1
    D1 -->|No| D3
    D1 -->|Sí| D2
    D2 -->|No| P4b --> D1
    D2 -->|Sí| P3 --> P4 --> D1
    D3 ~~~ P4b
    D3 -->|No| M2 --> Fin
    D3 -->|Sí| M1 --> Fin
```