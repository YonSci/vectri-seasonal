# Advanced Malaria Modelling with VECTRI

**Seasonal malaria outlooks, automation, and deployment**

[![Deploy to Netlify](https://www.netlify.com/img/deploy/button.svg)](https://app.netlify.com/start/deploy?repository=https://github.com/YonSci/vectri-mkdocs)
[![Documentation](https://img.shields.io/badge/docs-MkDocs-blue.svg)](https://vectri-emi-smhi.netlify.app/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

🌐 Website: https://vectri-emi-smhi.netlify.app/
🌐 Seasonal Site: https://vectri-seasonal.netlify.app/

Welcome to the workshop documentation site for **Advanced Malaria Modelling with VECTRI**—a one-week training (April 20–24, 2026) focused on building and operating an end-to-end **seasonal malaria outlook** pipeline: observational climate data, **C3S** multi-model seasonal forecasts, bias correction and probabilities, **VECTRI** modelling, and operational bulletin and dashboard-style outputs for Ethiopia.

## Overview

This training strengthens technical capacity at the **Ethiopian Meteorological Institute (EMI)** and partner institutions to run a fully automated workflow from observations and seasonal forecasts to VECTRI-driven outlook products. It is developed in collaboration between the **Swedish Meteorological and Hydrological Institute (SMHI)**, **International Livestock Research Institute (ILRI)**, and **Lersha**.

| | |
|---|---|
| **Dates** | April 20–24, 2026 |
| **Format** | In-person (lectures, practical exercises, discussions) |
| **Participants** | 10–15 |
| **Focus regions / seasons** | Ethiopia target grid; **Belg (MAM)** and **Kiremt (JJAS)** seasonal exercises |

### Partners

- **EMI** — Ethiopian Meteorological Institute  
- **SMHI** — Swedish Meteorological and Hydrological Institute  
- **ILRI** — International Livestock Research Institute  
- **Lersha** — Digital agriculture / advisory (Ethiopia)

### Funding

Financed by the **Swedish International Development Cooperation Agency (Sida)** under **Water and Climate Change Services for Africa, Ethiopia (WACCA-E), phase 2**.

## Expected workshop outputs

By the end of the week, participants will have produced:

1. A cleaned **observational Ethiopia climate pipeline** (CHIRPS rainfall; ERA5-Land or CHIRTS temperature).  
2. A **CHIRPS-aligned target grid**, land mask, and historical period split.  
3. A **February-initialized MAM / Belg** seasonal workflow and an **April-initialized JJAS / Kiremt** workflow.  
4. Hindcast verification, **bias-correction** diagnostics, and **probability** products.  
5. **VECTRI-ready** inputs and prototype **forecast-driven malaria outlook** products for **2026**.  
6. An **automated processing** script, bulletin-oriented outputs, and a **draft dashboard** concept.

## Daily themes (summary)

| Day | Theme |
|-----|--------|
| **1** | Foundations and observational baseline — climate–malaria context, Ethiopia grid/mask, baseline VECTRI inputs |
| **2** | Exercise 1: February init → MAM / Belg — C3S access, preprocessing, regridding, hindcast verification |
| **3** | Calibration and Exercise 2: April init → JJAS — quantile mapping, probabilities, JJAS ensemble products |
| **4** | VECTRI integration — forecast-driven inputs, seasonal runs, interpretation, validation |
| **5** | Operationalization — automation, bulletins, dashboards, versioning, roadmap |

## Technologies

- **MkDocs** + **Material for MkDocs** — documentation site  
- **Python 3.10+** — pandas, xarray, matplotlib, cartopy, rioxarray, cdsapi, netCDF  
- **VECTRI** (ICTP) — climate-driven malaria transmission model  
- **CHIRPS**, **ERA5-Land** / **CHIRTS**, **C3S** seasonal multi-model forecasts  
- **Jupyter** / **VS Code** — hands-on exercises  
- **Binder** — optional cloud notebooks (see site)  
- **Netlify** — static hosting  

## Repository layout

```
vectri-seasonal/
├── docs/
│   ├── index.md                 # Workshop home page
│   ├── prerequisites.md
│   ├── setup.md
│   ├── schedule.md
│   ├── lessons.md
│   ├── assessments.md
│   ├── collaboration.md
│   ├── quizzes/
│   ├── scripts/                 # Data download helpers
│   ├── assets/
│   └── overrides/partials/      # Theme overrides (e.g. footer)
├── mkdocs.yml
├── requirements.txt
├── netlify.toml
├── README.md
└── LICENSE
```

## Local build

```bash
pip install -r requirements.txt
mkdocs serve    # development server
# mkdocs build  # static site in site/
```

## Interactive features (site)

- Chapter quizzes and lesson notebooks (where linked)  
- **Binder** launch for Jupyter (see workshop home page)  
- Collaboration pad for live Q&A during sessions  

## Development

- Match existing style and update docs when you change behaviour or structure.  
- Run `mkdocs build` before publishing.  

## Contact

**Yonas Mersha** — [Y.Mersha@cgiar.org](mailto:Y.Mersha@cgiar.org)

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE).

## Acknowledgments

- **Sida** — funding  
- **SMHI**, **ILRI**, **Lersha**, **EMI** — partnership and delivery  
- Workshop participants and contributors  

## Additional resources

- [VECTRI](https://vectri.org)  
- [Copernicus CDS](https://cds.climate.copernicus.eu/) (C3S seasonal and other products)  
- [CHIRPS](https://www.chc.ucsb.edu/data/chirps)  
- [MkDocs](https://www.mkdocs.org/) · [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)  

---

<div align="center">

Built for climate-informed seasonal malaria outlooks in Ethiopia  

© 2026 VECTRI seasonal outlook workshop (SMHI · ILRI · Lersha · EMI)

</div>
