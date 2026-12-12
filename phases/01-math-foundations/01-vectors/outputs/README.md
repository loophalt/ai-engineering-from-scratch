# Artefact: vector cheat-sheet

| Operation | Formula | Used for |
| --- | --- | --- |
| Add | `a + b` element-wise | Residual connections, updates |
| Scale | `k·a` | Learning-rate steps |
| Dot | `Σ aᵢbᵢ` | Attention scores, linear layers |
| Norm | `√(a·a)` | Gradient clipping, normalization |
| Cosine | `a·b / (‖a‖‖b‖)` | Embedding search, dedupe |

Rule of thumb: meaning → cosine; magnitude matters → dot.
