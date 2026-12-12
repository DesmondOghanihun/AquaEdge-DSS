# AquaEdge-DSS

**A Telecommunications-Enabled Edge AI Framework for Intelligent Aquaculture Water Quality Monitoring and Decision Support in Developing Countries**

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3+-orange.svg)](https://scikit-learn.org/)
[![React Native](https://img.shields.io/badge/React%20Native-Expo-61DAFB.svg)](https://expo.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Research%20Prototype-brightgreen.svg)](#)

**Developed by Desmond Oghanihun Ugegeh**  
Department of Marine Science, Faculty of Science  
University of Delta, Agbor, Delta State, Nigeria.

---

## Overview

Intensive aquaculture in developing countries loses substantial production to preventable water-quality degradation because continuous, affordable monitoring is absent. This repository contains the complete, reproducible implementation of a four-layer framework designed to address this challenge:

1. **Sensing Layer** — Seven physicochemical parameters: oxidation-reduction potential (ORP), electrical conductivity (EC), total dissolved solids (TDS), turbidity, temperature, pH, and dissolved oxygen.
2. **Telecommunications Layer** — LoRaWAN pond-to-gateway uplink, with optional NB-IoT gateway-to-cloud backhaul.
3. **Edge AI Layer** — Lightweight tree-ensemble machine learning classifiers deployed locally, reducing dependence on continuous cloud connectivity.
4. **Decision Support Layer** — React Native mobile dashboard translating machine learning predictions into actionable aquaculture management alerts.

The framework demonstrates the technical feasibility of a locally operating, battery-powered, AI-enabled aquaculture monitoring node, with an estimated hardware cost of USD 15–25 per node.

The project integrates aquaculture science, telecommunications, embedded intelligence, machine learning, and mobile software engineering to support affordable precision aquaculture in resource-constrained environments.

## Key Results

| Metric | Value |
|---|---:|
| Random Forest accuracy (noise-injected, leakage-audited) | **96.29%** |
| Random Forest macro-F1 | **0.9602** |
| XGBoost accuracy | 95.59% |
| Majority-class baseline | 30.86% |
| Random Forest model artifact size | 1.6 MB |
| LoRaWAN mean latency | 53.49 ms |
| NB-IoT mean latency | 20.59 ms |
| LoRaWAN energy per 10-byte packet | **20.01 mJ** |
| NB-IoT energy per 10-byte packet | 90.05 mJ |
| LoRaWAN energy advantage | **4.5×** |

---

## Repository Structure

```text
AquaEdge-DSS/
│
├── AquaDSS/                      # React Native (Expo) DSS prototype
│   ├── src/app/index.tsx         # Main dashboard screen
│   ├── src/app/_layout.tsx       # Router layout
│   ├── package.json
│   └── ...
│
├── data/
│   └── fishpond_dataset_multiclass_2153.csv
│
├── figures/                      # Publication-quality figures (300 DPI)
│   ├── network_eval.png
│   ├── energy_comparison.png
│   ├── model_comparison.png
│   ├── confusion_matrix.png
│   ├── feature_importance.png
│   └── app_critical_state.png
│
├── models/
│   ├── edge_model_rf.pkl
│   └── edge_model_xgb.pkl
│
├── download_data.py              # Dataset downloader
├── leakage_probe.py              # Leakage detection probe
├── network_sim.py                # LoRaWAN vs NB-IoT simulation
├── train_edge_model.py           # Model training and evaluation
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## Quick Start

### Prerequisites

Ensure the following software is installed:

- Python 3.11+
- Node.js 18+
- Git
- npm
- Expo CLI (available through npx)

### 1. Clone the Repository

```bash
git clone https://github.com/DesmondOghanihun/AquaEdge-DSS.git

cd AquaEdge-DSS
```

### 2. Set Up the Python Environment

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### 3. Download the Dataset

```bash
python download_data.py
```

The dataset contains 2,153 samples, seven sensor features, and four water-quality severity classes. It will be saved in the `data/` directory.

### 4. Run the Telecommunications Simulation

```bash
python network_sim.py
```

**Expected outputs:**

- Console-based latency and energy statistics.
- `figures/network_eval.png`
- `figures/energy_comparison.png`

### 5. Run the Leakage Detection Probe

```bash
python leakage_probe.py
```

This diagnostic script identifies features that may act as deterministic predictors of the target label, helping detect potential information leakage, particularly in synthetic datasets.

### 6. Train and Evaluate the Edge AI Models

```bash
python train_edge_model.py
```

**Expected outputs:**

- Random Forest and XGBoost model evaluation.
- Accuracy and macro-F1 scores.
- Classification reports.
- `models/edge_model_rf.pkl`
- `models/edge_model_xgb.pkl`
- `figures/confusion_matrix.png`
- `figures/feature_importance.png`
- `figures/model_comparison.png`

### 7. Launch the Mobile Decision Support Prototype

Navigate to the mobile application directory:

```bash
cd AquaDSS
```

**Windows memory configuration:**

```powershell
$env:NODE_OPTIONS="--max-old-space-size=2048"
```

Install dependencies:

```bash
npm install
```

Launch the application:

```bash
npx expo start --web
```

Open the following address in your browser:

```text
http://localhost:8081
```

The dashboard renders simulated sensor readings and demonstrates water-quality status transitions:

**Normal → Warning → Critical**

The Critical state includes actionable management directives, such as activating an aerator immediately.

---

## Methodology Summary

### 1. Leakage-Audited Machine Learning Evaluation

The dataset's class labels were generated using deterministic thresholds applied to the same physicochemical features. This introduces a potential risk of overly optimistic model performance.

To obtain more conservative and deployment-oriented estimates, the implementation applies the following evaluation procedures:

1. **Column exclusion:** `sample_id` and `timestamp` are removed from the predictive feature set.
2. **Single-feature leakage probe:** Individual features are evaluated; features exceeding 97% single-feature cross-validation accuracy are flagged for investigation.
3. **Sensor noise injection:** Gaussian noise is introduced at 5% of each feature's standard deviation to simulate low-cost sensor variability.
4. **Label noise injection:** Five percent of the labels are randomly flipped to simulate ground-truth annotation errors.
5. **Model evaluation:** Random Forest and XGBoost are evaluated against a majority-class baseline.

These procedures provide a more conservative assessment of model robustness. However, validation against independently collected field measurements remains necessary before real-world deployment.

### 2. Telecommunications Simulation

The telecommunications evaluation uses Monte Carlo simulation with 5,000 packets, log-normal latency distributions, and datasheet-derived energy estimates.

**LoRaWAN configuration:**

- Transceiver: SX1276
- Spreading factor: SF7
- Bandwidth: 125 kHz
- Payload: 10 bytes

**NB-IoT configuration:**

- Module: Quectel BC95
- Payload: 10 bytes

The evaluation compares communication latency and energy consumption to identify an appropriate telecommunications architecture for low-power aquaculture monitoring.

### 3. Decision Support Thresholds

The prototype implements water-quality thresholds for Nile tilapia (*Oreochromis niloticus*).

| Parameter | Warning | Critical |
|---|---|---|
| Dissolved oxygen | < 5.0 mg/L | < 4.0 mg/L |
| pH | — | < 6.5 or > 9.0 |
| Temperature | > 30°C | > 32°C |
| Total ammonia nitrogen (TAN) | — | > 0.5 mg/L |

These thresholds are implemented as prototype decision-support rules and should be calibrated against local production conditions, species requirements, life stages, and validated water-quality guidelines before operational use.

---

## Results and Figures

### Figure 6 — Telecommunications Latency Distribution

![Network Latency](figures/network_eval.png)

LoRaWAN mean latency = 53.49 ms, while NB-IoT mean latency = 20.59 ms. Both are substantially below the application's tolerance for 15-minute reporting intervals.

### Figure 7 — Energy Consumption Comparison

![Energy Comparison](figures/energy_comparison.png)

LoRaWAN consumes 20.01 mJ per packet compared with 90.05 mJ for NB-IoT, representing approximately 4.5 times lower energy consumption under the simulated conditions.

### Figure 8 — Machine Learning Model Comparison

![Model Comparison](figures/model_comparison.png)

Random Forest achieved 96.29% accuracy, XGBoost achieved 95.59%, while the majority-class baseline achieved 30.86%.

### Figure 9 — Random Forest Confusion Matrix

![Confusion Matrix](figures/confusion_matrix.png)

The confusion matrix illustrates classification performance across the four water-quality severity classes. Misclassifications concentrate around adjacent severity boundaries.

### Figure 10 — Feature Importance

![Feature Importance](figures/feature_importance.png)

Dissolved oxygen and turbidity are among the dominant predictive features in the evaluated model.

### Figure 11 — Mobile Decision Support Dashboard

![AquaDSS Dashboard](figures/app_critical_state.png)

The dashboard illustrates an example Critical water-quality state, including the management directive:

**"Activate aerator immediately."**

---

## Research Significance and Applications

AquaEdge-DSS contributes to the development of affordable, intelligent aquaculture monitoring systems through the integration of:

- **Aquaculture and Fisheries Science:** Supporting improved pond water-quality monitoring and management.
- **Artificial Intelligence and Machine Learning:** Applying lightweight predictive models to water-quality classification.
- **Edge Computing:** Supporting local inference without requiring continuous cloud connectivity.
- **Telecommunications Engineering:** Evaluating LoRaWAN and NB-IoT communication architectures.
- **Mobile Application Development:** Translating predictive outputs into practical management recommendations.
- **Environmental Data Science:** Supporting data-driven assessment of aquatic environmental conditions.

### Potential Applications

The framework is particularly relevant to:

- Smallholder fish farmers in Nigeria and other developing countries.
- Tilapia and catfish production systems.
- Low-cost aquaculture monitoring installations.
- Smart and precision aquaculture research.
- Aquaculture extension and advisory services.
- AI-driven environmental monitoring and decision support.

---

## Limitations and Future Development

AquaEdge-DSS is a research prototype. Its current implementation includes dataset-driven model evaluation and simulated telecommunications performance.

Future development will focus on:

1. Integration of physical water-quality sensors.
2. Hardware implementation using ESP32 or compatible microcontrollers.
3. Real-world LoRaWAN gateway integration.
4. Deployment of optimised machine learning models on edge devices.
5. Field validation using independently collected fish pond measurements.
6. Expansion to additional aquaculture species and production systems.
7. Integration of cloud-based data storage and analytics where connectivity permits.
8. Development of predictive alerts for early detection of water-quality deterioration.

The long-term objective is to establish a scalable, affordable, and locally deployable intelligent aquaculture monitoring and decision-support ecosystem.

---

## Citation

If you use this repository, its implementation, or associated research findings in academic or professional work, please acknowledge the author.

**Suggested citation:**

Ugegeh, D. O. (2026). *A telecommunications-enabled edge AI framework for intelligent aquaculture water quality monitoring and decision support in developing countries*. Research software repository, GitHub.

**BibTeX:**

```bibtex
@software{ugegeh2026aquaedge,
  author = {Ugegeh, Desmond Oghanihun},
  title = {A Telecommunications-Enabled Edge AI Framework
           for Intelligent Aquaculture Water Quality Monitoring
           and Decision Support in Developing Countries},
  year = {2026},
  url = {https://github.com/DesmondOghanihun/AquaEdge-DSS},
  version = {1.0.0},
  institution = {University of Delta, Agbor, Nigeria}
}
```

---

## Related Research

The development of this project aligns with the author's broader research interests in aquatic environmental monitoring, computational ecology, geospatial intelligence, machine learning, and digital technologies for sustainable aquatic resource management.

Selected related publications include:

1. **Ugegeh, D. O., et al. (2025).** ICT-Driven Integration of Remote Sensing and GIS for Aquatic Productivity and Pollution Risk Assessment in the Bight of Benin. *The IUP Journal of Telecommunications*, 17(3), 33–52. https://doi.org/10.71329/IUPJTC/2025.17.3.33-52

2. **Ugegeh, D. O., et al. (2026).** Market validation and conceptual design of a proposed conceptual framework for aquaculture disease management in Delta State, Nigeria. *BMC Agriculture*, 2, Article 37.

3. **Ugegeh, D. O., et al. (2025).** An Assessment of Historical Trends in Water Resource Management and Utilization in Nigeria. *Journal of Applied Sciences and Environmental Management*, 29(10), 3164–3168. https://doi.org/10.4314/jasem.v29i10.19

---

## License

This project is distributed under the MIT License.

See the [LICENSE](LICENSE) file for details.

---

## Author and Contact

**Desmond Oghanihun Ugegeh**

Multidisciplinary Researcher | University Lecturer | Machine Learning Engineer | Software Developer | Geospatial Data Scientist

**Institutional Affiliation:**  
Department of Marine Science, Faculty of Science  
University of Delta, Agbor  
Delta State, Nigeria.

**Research Interests:**
- Artificial Intelligence and Machine Learning
- Computational Ecology and Fisheries Science
- Aquaculture Technology and Smart Farming
- Environmental Data Science
- GIS and Remote Sensing
- Edge AI and Telecommunications
- Water Quality Assessment and Environmental Management
- Software Engineering and Digital Innovation

**Professional and Academic Profiles:**

- GitHub: https://github.com/DesmondOghanihun
- LinkedIn: https://www.linkedin.com/in/desmond-ugegeh-176a03a0
- Google Scholar: https://scholar.google.com/citations?user=m3msS7AAAAAJ
- ORCID: https://orcid.org/0000-0001-5678-9205
- Kaggle: https://www.kaggle.com/desmondogha

**Email:** desmond.ugegeh@unidel.edu.ng

**Project Repository:**  
https://github.com/DesmondOghanihun/AquaEdge-DSS

For questions, research collaborations, technical discussions, or reproducibility enquiries, please open a GitHub Issue or contact the author.

---

**AquaEdge-DSS | Intelligent Aquaculture Through Edge AI, Telecommunications and Data-Driven Decision Support.**

© 2026 Desmond Oghanihun Ugegeh. All rights reserved, subject to the MIT License.