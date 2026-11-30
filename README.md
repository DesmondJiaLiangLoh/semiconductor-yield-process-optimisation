# Semiconductor Yield Analytics & Process Optimisation

**Flagship industrial statistics project | Carsem M-Site | UUM | 2010**

Industrial practicum research translated into production-floor improvement with engineers and technicians. The author reports a subsequent Process Engineer job offer. Original tools: SPSS and Excel. Modern reference: Python.

[Original methodology and deliverables digest](docs/historical-methodology.md) · [Statistical integrity review](docs/statistical-review.md) · [Website case study](https://desmondjialiangloh.github.io/semiconductor-yield-process-optimisation.html) · [Interactive results](https://desmondjialiangloh.github.io/semiconductor-demo.html)

```mermaid
flowchart LR
 A[Defect data] --> B[PCA and clustering] --> C[Yield regression] --> D[Physical experiment] --> E[Production implementation] --> F[Capability follow-up]
```

## Run the modern reference
Python 3.11+; `pip install -r requirements.txt`; `python demo/analysis.py`; `python -m unittest discover -s demo -v`. The notebook calls the same analysis. Synthetic data are generated deterministically; no original company data are shipped.

Historical results and modern synthetic results are separate. No native SPSS or Excel files were supplied. Original Word deliverables are withheld pending review of third-party publication rights.
