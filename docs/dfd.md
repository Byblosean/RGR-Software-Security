# DFD — діаграма потоків даних

```mermaid
flowchart TB
    U[Користувач]

    subgraph TB1["TB1 — Контейнерне середовище"]
        N[Nginx]

        subgraph TB2["TB2 — Внутрішні компоненти"]
            W([Django / Gunicorn])
            D([Daphne])
            C([Channels Worker])
            DB[(PostgreSQL)]
            R[(Redis)]
            FS[(File Storage)]
        end

        subgraph TB3["TB3 — Сервіс метаданих"]
            M([Metadata Server])
        end
    end

    U <-->|HTTP / HTTPS| N
    N <-->|HTTP| W
    N <-->|WebSocket| D
    W <-->|SQL| DB
    W <-->|Cache / Sessions| R
    D <-->|Messages| R
    R <-->|Events| C
    C <-->|SQL| DB
    W <-->|Files| FS
    N -->|Read files| FS
    W <-->|HTTP| M
```
