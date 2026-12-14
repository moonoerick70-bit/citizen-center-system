# Main Menu Flowchart (Mermaid)

```mermaid
flowchart TD
    A([Start]) --> B[Load saved records]
    B --> C{Records available?}
    C -- No --> D[Create sample records]
    C -- Yes --> E[Display menu]
    D --> F[Save sample records]
    F --> E
    E --> G[Read and validate choice]
    G --> H{Choice}
    H -- Register --> I[Validate details and add client]
    H -- Serve --> J[Serve priority first, otherwise normal]
    H -- Cancel --> K[Remove pending request and push undo stack]
    H -- Undo --> L[Pop stack and requeue request]
    H -- Search/Sort/Reports --> M[Run selected algorithm]
    H -- Save --> N[Write JSON, CSV and index]
    H -- Exit --> O[Save all records]
    I --> E
    J --> E
    K --> E
    L --> E
    M --> E
    N --> E
    O --> P([Stop])
```
