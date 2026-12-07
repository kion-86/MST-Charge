# MST-Charge

**Multimodal Spatio-Temporal Modeling for Multi-City Urban Electric Vehicle Charging Demand Forecasting**

Yi Yu, Yanqiang Tu, Yuzheng Yan, Guanghao Li, and Wuman Luo

MST-Charge is a multimodal spatio-temporal framework for station-level, day-ahead electric vehicle (EV) charging demand forecasting. This project adapts multimodal spatio-temporal modeling to the CHARGED benchmark and studies how historical charging demand can be combined with heterogeneous station context.

The framework uses:

- 168 hours of historical station-level charging demand;
- frozen 1024-dimensional satellite-image features;
- 640-dimensional structured points-of-interest (POI) features;
- city-normalized station coordinates; and
- a distance-weighted 24-nearest-neighbor station graph.

The prediction target is the next 24 hourly charging-energy values, measured in kWh.

> **Release status — preliminary.** This repository provides the paper-facing project description, architecture illustrations, protocol summary, data-access notes, and standalone evaluation utilities. The original Full-A training implementation, complete preprocessing pipeline, exact run manifests, frozen software environment, and trained checkpoints are not included yet. The configuration file is a summary of the manuscript settings, not an executable reproduction configuration. The evaluation utility in this repository is newly prepared and is not claimed to be the original evaluation code used for the reported experiments. Accordingly, this preliminary release does not reproduce the paper's training runs end to end.

## Architecture

![MST-Charge architecture](assets/architecture.png)

The spatial expert module and patch decoder are illustrated separately:

![Spatial experts and decoder](assets/spatial_experts_decoder.png)

For a concise description of the model components and information flow, see [Method Overview](docs/method.md).

## Dataset

The experiments use five cities from the [CHARGED dataset](https://doi.org/10.1038/s41597-025-05584-7). The selected subset contains 1,939 charging stations in total.

| City code | Stations | Stations with valid image features |
| --- | ---: | ---: |
| AMS | 800 | 799 |
| LOA | 229 | 225 |
| MEL | 63 | 63 |
| SPO | 47 | 47 |
| SZH | 800 | 95 |
| **Total** | **1,939** | **1,189** |

Raw station data, satellite imagery, and derived feature arrays are not redistributed in this repository. Obtain the dataset through the original CHARGED publication and follow its access and license conditions. See [Data Preparation](data/README.md) for the required input modalities and preparation notes.

## Experimental protocol

The manuscript reports a 168-hour historical input window and a 24-hour prediction horizon. The main benchmark uses city-wise training with random seeds 42, 43, and 44; model checkpoints are selected using validation WAPE. The ablation study follows a separate joint-source protocol with seed 43 and reports validation results for AMS and SZH.

A descriptive summary of the reported settings is provided in [`configs/main_protocol.json`](configs/main_protocol.json). **This file is not a complete executable configuration.** Exact preprocessing, split indices, data ordering, and training entry points must be recovered from the original experiment package before the runs can be reproduced.

## Repository contents

```text
MST-Charge/
├── README.md
├── CITATION.cff
├── LICENSE-STATUS.md
├── requirements.txt
├── .gitignore
│
├── assets/
│   ├── architecture.png
│   └── spatial_experts_decoder.png
│
├── configs/
│   ├── README.md
│   └── main_protocol.json
│
├── data/
│   ├── README.md
│   └── cities.csv
│
├── model/
│   └── README.md
│
├── checkpoints/
│   └── README.md
│
├── mst_charge/
│   ├── __init__.py
│   └── metrics.py
│
├── scripts/
│   └── evaluate_predictions.py
│
├── tests/
│   └── test_metrics.py
│
├── docs/
│   ├── method.md
│   ├── evaluation.md
│   ├── references.md
│   └── release_checklist.md
│
└── .github/
    └── workflows/
        └── tests.yml
```

Numerical result tables and per-run result files are intentionally not distributed as part of this code repository. Please refer to the manuscript for the reported experimental findings.

## Installation

Python 3.10 or newer is recommended.

```bash
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## Evaluation utility

The repository includes a standalone script for evaluating predictions for **one city and one random seed**. The input file must be an NPZ archive containing:

- `y_true`: ground-truth charging energy in physical kWh;
- `y_pred`: predicted charging energy in physical kWh; and
- `mask`: a boolean validity mask.

All three arrays must have identical shapes. Invalid entries are excluded from the metrics.

```bash
python scripts/evaluate_predictions.py --input path/to/predictions.npz
```

The script reports WAPE (%), MAE (kWh), RMSE (kWh), and the number of valid observations. For the manuscript's multi-city, multi-seed summary, evaluate each city/seed separately, aggregate the city-level metrics according to the manuscript protocol, and then calculate the mean and sample standard deviation across seeds. See [Evaluation Utility](docs/evaluation.md) for metric definitions and aggregation notes.

Run the included unit tests with:

```bash
python -m unittest discover -s tests -v
```

## Training code and checkpoints

The original Full-A implementation and its trained weights are not included in this preliminary release. The `model/` and `checkpoints/` directories document the materials required for a complete release. The original project-specific modules, data adapters, training and inference entry points, exact dependencies, and checkpoints must be recovered from the archived experiment environment and checked against the recorded source fingerprints.

No reconstructed or substitute model is presented as the implementation that generated the manuscript's experimental results. See [Model Implementation](model/README.md), [Checkpoint Notes](checkpoints/README.md), and the [Public Release Checklist](docs/release_checklist.md).

## References and attribution

The project builds on prior work and datasets, including:

- Guo et al. (2025), *A City-scale and Harmonized Dataset for Global Electric Vehicle Charging Demand Analysis*, Scientific Data. [https://doi.org/10.1038/s41597-025-05584-7](https://doi.org/10.1038/s41597-025-05584-7)
- Xu et al. (2026), *MoST: A Foundation Model for Multi-modality Spatio-temporal Traffic Prediction*, KDD 2026. [https://doi.org/10.1145/3770854.3780162](https://doi.org/10.1145/3770854.3780162)
- Liu et al. (2024), *RemoteCLIP: A Vision Language Foundation Model for Remote Sensing*.

See [References and Provenance](docs/references.md). Please preserve the attribution and license notices of all upstream software and models if they are added in a future release.

## Citation

Please cite the accompanying manuscript when its final bibliographic information becomes available. The [`CITATION.cff`](CITATION.cff) file provides preliminary citation metadata and will be updated when the publication details are confirmed. No publication status or DOI is claimed for MST-Charge in this preliminary repository.

## License

No open-source license has been selected for this repository. Public redistribution should wait until the authors and relevant institutions have confirmed the rights to release the project materials. Third-party datasets, pretrained models, and upstream code remain subject to their respective terms. See [License Status](LICENSE-STATUS.md).
