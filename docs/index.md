<div class="hero-banner" markdown>

# Advanced Malaria Modelling with VECTRI

## Seasonal malaria outlooks, automation, and deployment

**One-Week Training Workshop**

<span class="workshop-date">📅 April 20–24, 2026</span>

</div>

<style>
.vectri-carousel {
  position: relative;
  max-width: 100%;
  margin: 2rem 0;
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0,0,0,0.1);
  overflow: hidden;
}

.carousel-container {
  position: relative;
  width: 100%;
  height: 500px;
  overflow: hidden;
}

.carousel-slide {
  display: none;
  width: 100%;
  height: 100%;
  position: absolute;
  opacity: 0;
  transition: opacity 0.6s ease-in-out;
}

.carousel-slide.active {
  display: block;
  opacity: 1;
}

.carousel-slide img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  background: #f8f9fa;
}

.carousel-content {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: linear-gradient(to top, rgba(0,0,0,0.8), transparent);
  color: white;
  padding: 2rem;
  text-align: center;
}

.carousel-content h4 {
  margin: 0 0 0.5rem 0;
  font-size: 1.5rem;
  color: white;
}

.carousel-content p {
  margin: 0;
  font-size: 1rem;
  opacity: 0.95;
}

.carousel-nav {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  background: rgba(255, 255, 255, 0.9);
  border: none;
  width: 50px;
  height: 50px;
  border-radius: 50%;
  cursor: pointer;
  font-size: 24px;
  color: #1a237e;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  z-index: 10;
  box-shadow: 0 2px 8px rgba(0,0,0,0.2);
}

.carousel-nav:hover {
  background: white;
  transform: translateY(-50%) scale(1.1);
  box-shadow: 0 4px 12px rgba(0,0,0,0.3);
}

.carousel-nav.prev {
  left: 20px;
}

.carousel-nav.next {
  right: 20px;
}

.carousel-indicators {
  position: absolute;
  bottom: 20px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  gap: 10px;
  z-index: 10;
}

.carousel-indicator {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.5);
  border: 2px solid white;
  cursor: pointer;
  transition: all 0.3s ease;
}

.carousel-indicator.active {
  background: white;
  transform: scale(1.2);
}

@media (max-width: 768px) {
  .carousel-container {
    height: 400px;
  }
  
  .carousel-nav {
    width: 40px;
    height: 40px;
    font-size: 20px;
  }
  
  .carousel-nav.prev {
    left: 10px;
  }
  
  .carousel-nav.next {
    right: 10px;
  }
  
  .carousel-content {
    padding: 1.5rem;
  }
  
  .carousel-content h4 {
    font-size: 1.2rem;
  }
  
  .carousel-content p {
    font-size: 0.9rem;
  }
}
</style>

<div class="vectri-carousel">
  <div class="carousel-container">
    <div class="carousel-slide active">
      <img src="assets/img/spatial_map_vector.png" alt="Mosquito Density Spatial Map" />
      <div class="carousel-content">
        <h4>Spatial Patterns</h4>
        <p>Time-averaged mosquito density showing transmission hotspots</p>
      </div>
    </div>
    <div class="carousel-slide">
      <img src="assets/img/temporal_series_vector.png" alt="Vector Density Time Series" />
      <div class="carousel-content">
        <h4>Temporal Dynamics</h4>
        <p>Seasonal cycles in vector populations over time</p>
      </div>
    </div>
    <div class="carousel-slide">
      <img src="assets/img/spatial_map_eir.png" alt="EIR Spatial Map" />
      <div class="carousel-content">
        <h4>Disease Metrics</h4>
        <p>Entomological Inoculation Rate (EIR) distribution</p>
      </div>
    </div>
    <div class="carousel-slide">
      <img src="assets/img/monthly_clim_vector_density.png" alt="Monthly Climatology" />
      <div class="carousel-content">
        <h4>Seasonal Analysis</h4>
        <p>Average seasonal cycle of vector density</p>
      </div>
    </div>
    <div class="carousel-slide">
      <img src="assets/img/seasonal_map_vector_density.png" alt="Seasonal Spatial Maps" />
      <div class="carousel-content">
        <h4>Seasonal Maps</h4>
        <p>Transmission patterns across different seasons</p>
      </div>
    </div>
    <div class="carousel-slide">
      <img src="assets/img/correlation_matrix.png" alt="Correlation Matrix" />
      <div class="carousel-content">
        <h4>Variable Relationships</h4>
        <p>Correlations between key VECTRI variables</p>
      </div>
    </div>
    
    <button class="carousel-nav prev" onclick="changeSlide(-1)">‹</button>
    <button class="carousel-nav next" onclick="changeSlide(1)">›</button>
    
    <div class="carousel-indicators" id="indicators"></div>
  </div>
</div>

<script>
let currentSlide = 0;
const slides = document.querySelectorAll('.carousel-slide');
const totalSlides = slides.length;
let autoSlideInterval;

// Create indicators
const indicatorsContainer = document.getElementById('indicators');
for (let i = 0; i < totalSlides; i++) {
  const indicator = document.createElement('div');
  indicator.className = 'carousel-indicator' + (i === 0 ? ' active' : '');
  indicator.onclick = () => goToSlide(i);
  indicatorsContainer.appendChild(indicator);
}

function showSlide(index) {
  slides.forEach((slide, i) => {
    slide.classList.toggle('active', i === index);
  });
  
  const indicators = document.querySelectorAll('.carousel-indicator');
  indicators.forEach((indicator, i) => {
    indicator.classList.toggle('active', i === index);
  });
}

function changeSlide(direction) {
  currentSlide = (currentSlide + direction + totalSlides) % totalSlides;
  showSlide(currentSlide);
  resetAutoSlide();
}

function goToSlide(index) {
  currentSlide = index;
  showSlide(currentSlide);
  resetAutoSlide();
}

function nextSlide() {
  currentSlide = (currentSlide + 1) % totalSlides;
  showSlide(currentSlide);
}

function resetAutoSlide() {
  clearInterval(autoSlideInterval);
  autoSlideInterval = setInterval(nextSlide, 5000); // Change slide every 5 seconds
}

// Initialize auto-slide
resetAutoSlide();

// Pause on hover
const carousel = document.querySelector('.vectri-carousel');
carousel.addEventListener('mouseenter', () => clearInterval(autoSlideInterval));
carousel.addEventListener('mouseleave', resetAutoSlide);
</script>

## Overview

This training is designed to support participants from the **Ethiopian Meteorological Institute (EMI)** in strengthening technical capacity to build and operate a fully automated, end-to-end **seasonal malaria outlook** system using observational climate data pipelines, **C3S** multi-model seasonal forecasts, bias correction, probability estimation, **VECTRI** malaria modeling, and operational bulletin and dashboard production—to enhance malaria early warning systems and support evidence-based public health interventions in Ethiopia.

In particular, this training is prepared in collaboration between the **Swedish Meteorological and Hydrological Institute (SMHI)**, **International Livestock Research Institute (ILRI)**, and **Lersha** to support EMI staff. This training is financed by the **Swedish International Development Cooperation Agency (Sida)** as part of the **Water and Climate Change Services for Africa, Ethiopia (WACCA-E), phase 2** project.

Hands-on work uses an **Ethiopia target grid** and exercises aligned to the **Belg** (MAM) and **Kiremt** (JJAS) seasons.

!!! tip "Finding Day 6 — Observational pipeline lessons"
    The site uses **tabs** at the top. Open the **Lessons** tab, then expand **Day 6 - Observational pipeline** in the left sidebar to see all steps (overview, CHIRPS download, QC, grid/mask, standardization, documentation). You can also go straight to the [Day 6 overview](day6/index.md).

---

## Workshop Details

| | |
|---|---|
| **Dates** | Monday–Friday, April 20–24, 2026 |
| **Time** | 09:00–17:00 daily (UTC+03:00, Addis Ababa) |
| **Duration** | 5 days |
| **Format** | In-person (lectures, practical exercises, and discussions) |
| **Participants** | 10–15 participants |
| **Venue** | Elilly Hotel, Addis Ababa, Ethiopia |

---

## Target Audience

Technical staff from **EMI**, regional meteorological offices, and partner institutions (**10–15 participants**).

---

## Expected Workshop Outputs

By the end of the week, participants and teams will have produced:

1. A cleaned observational **Ethiopia climate pipeline** using **CHIRPS** rainfall and observational temperature data.
2. A **CHIRPS-aligned Ethiopia target grid**, land mask, and historical split definition.
3. A **February-initialized MAM / Belg** seasonal workflow and an **April-initialized JJAS / Kiremt** seasonal workflow.
4. Hindcast verification, bias-correction diagnostics, and probability products.
5. **VECTRI-ready** climate inputs and prototype **forecast-driven malaria outlook** products for **2026**.
6. An **automated processing script**, bulletin-ready outputs, and a **draft dashboard** concept.

---

## Daily overview

| Day | Theme | Main focus |
|-----|-------|------------|
| **Day 1** | Foundations and observational baseline | Climate–malaria context, observational pipeline, Ethiopia target grid and mask, baseline VECTRI inputs. |
| **Day 2** | Exercise 1: February init → MAM / Belg | C3S data access, preprocessing, regridding, Belg aggregation, hindcast verification. |
| **Day 3** | Calibration and Exercise 2: April init → JJAS | Daily quantile mapping, probability estimation, April-initialized workflow, JJAS ensemble products. |
| **Day 4** | VECTRI integration and forecast-driven outlooks | VECTRI forecast inputs, seasonal experiments, output interpretation, validation. |
| **Day 5** | Operationalization, automation, deployment | Automated processing, bulletin products, dashboarding, versioning, operational roadmap. |

---

## Seasonal exercises (core)

- **Exercise 1:** February initialization → **MAM / Belg** climate outlook.  
- **Exercise 2:** April initialization → **JJAS / Kiremt** climate outlook.

---

## Detailed agenda

### Day 1 — Foundations, data architecture, and observational baseline

**Theme:** Building the Ethiopia observational climate pipeline and VECTRI baseline.  

**Objective:** Establish the climate–health context, define the Ethiopia target grid and mask, and build the baseline observational pipeline that will support calibration, validation, and VECTRI forcing.

| Session | Objective | Practical | Expected output |
|---------|-----------|-----------|-----------------|
| Data architecture for seasonal malaria outlooks | Present the end-to-end system architecture from observations to products. | Draw the system workflow as a pipeline. | System architecture diagram. |
| CHIRPS rainfall and observational temperature data access | Set up the observational datasets for Ethiopia. | Download sample rainfall and temperature files for Ethiopia. | Organized raw observational data archive. |
| Daily ingestion, preprocessing, QC, and diagnostic plots | Build a trusted observational dataset before any forecast calibration. | Generate QC plots: time-series checks, annual cycle plots, rainfall histograms, missing-data diagnostics, daily map previews. | QC report and diagnostic plot set. |
| Ethiopia target grid, CHIRPS-aligned mask, and data split | Define the common grid used throughout the training and split the historical period. | Create target grid, mask, and split configuration files. | Ethiopia target grid, mask, and split-ready dataset definition. |
| Preparing climate inputs for VECTRI using observations | Convert preprocessed observed rainfall and temperature into VECTRI-ready inputs. | Prepare one VECTRI-ready observational input example. | Baseline VECTRI forcing file from observations. |

### Day 2 — Exercise 1: February initialization to MAM / Belg outlook

**Theme:** Seasonal forecast setup and advanced modeling for Belg.  

**Objective:** Introduce the C3S daily multi-model seasonal systems and build the first Ethiopia seasonal workflow using February initialization for MAM / Belg.

| Session | Objective | Practical | Expected output |
|---------|-----------|-----------|-----------------|
| Introduction to C3S daily multi-model seasonal forecast products | Understand the seasonal systems and their structure before downloading. | Inspect product metadata and variable structure. | Model inventory sheet. |
| Downloading February-init C3S seasonal forecast data | Build a reproducible forecast download workflow for Belg. | Download sample February-initialized rainfall and temperature data. | February-initialized seasonal archive for Ethiopia processing. |
| Daily ingestion, unit conversion, and cumulative precipitation handling | Standardize seasonal forecast files for downstream use. | Convert raw model precipitation accumulations into daily totals. | Clean daily February-init forecast files. |
| Regridding to the CHIRPS-aligned target grid and masking | Bring all seasonal systems onto the same Ethiopia target grid. | Regrid one model to the common Ethiopia target grid and apply the mask. | Regridded and masked February-init forecast dataset. |
| Seasonal aggregation and Belg climate diagnostics | Generate Belg-relevant climate outlook variables from daily data. | Build MAM maps for rainfall and temperature. | Belg rainfall and temperature outlook maps. |
| Hindcast verification for Belg | Evaluate the Belg seasonal models against observations. | Compute basic skill metrics and maps. | Hindcast verification summary for Belg. |

### Day 3 — Calibration, probabilities, and Exercise 2: April initialization to JJAS

**Theme:** Calibration, probabilities, and the Kiremt seasonal outlook.  

**Objective:** Complete the calibration workflow for seasonal forecasts and build the second exercise using April initialization for JJAS / Kiremt.

| Session | Objective | Practical | Expected output |
|---------|-----------|-----------|-----------------|
| Member-wise daily quantile mapping bias correction | Correct systematic model biases before product generation or VECTRI forcing. | Run daily quantile mapping on one model and compare before/after distributions. | Bias-corrected seasonal members. |
| Bias-correction diagnostics | Verify that the correction improved the forecast climate distributions. | Produce a compact diagnostic panel for one location and a regional mean. | Bias-correction diagnostic figure set. |
| Probability estimation, correction, and tercile boundary estimation | Move from deterministic climate fields to probabilistic seasonal outlooks. | Generate tercile boundaries, below/normal/above probabilities, and reliability diagnostics. | Probability products and diagnostic plots. |
| Exercise 2 setup: April initialization for JJAS / Kiremt | Apply the same workflow to Ethiopia’s main rainy season. | Configure the April-init workflow. | April-init processing notebook and config. |
| Downloading and preprocessing April-init data | Build the JJAS seasonal forecast archive for Ethiopia. | Process one April-init model end to end. | Regridded and aggregated April-init dataset. |
| Multi-model ensemble development for JJAS | Build a robust ensemble product for operational use. | Combine multiple models into a draft JJAS climate outlook. | Multi-model JJAS seasonal outlook map set. |

### Day 4 — VECTRI integration and forecast-driven malaria outlook development

**Theme:** From calibrated seasonal climate forecasts to malaria outlook products.  

**Objective:** Prepare forecast-driven climate inputs for VECTRI, run seasonal malaria outlook experiments, and interpret the resulting outputs.

| Session | Objective | Practical | Expected output |
|---------|-----------|-----------|-----------------|
| Preparing seasonal forecast inputs for VECTRI | Turn calibrated rainfall and temperature fields into VECTRI-ready files. | Build a VECTRI forcing example from a corrected seasonal model output. | Forecast-based VECTRI input file. |
| Running VECTRI with seasonal model outputs | Demonstrate the forecast-to-VECTRI workflow. | Execute a sample VECTRI run. | Forecast-driven VECTRI simulation result. |
| VECTRI output interpretation | Learn how to interpret malaria-relevant model outputs for Ethiopia. | Examine VECTRI outputs and produce a short interpretation note. | Prototype VECTRI interpretation summary. |
| Out-of-sample validation | Validate the workflow on years not used for calibration. | Run a validation example and summarize findings. | Out-of-sample validation note. |
| Building 2026 operational forecast products | Produce a first operational-style malaria outlook package. | Build a draft 2026 seasonal malaria outlook package. | Prototype 2026 operational product set. |

### Day 5 — Operationalization, automation, dashboards, and bulletin production

**Theme:** Turning the research workflow into an EMI operational system.  

**Objective:** Automate the pipeline, package outputs for bulletin use, and define deployment options for dashboards and operational production.

| Session | Objective | Practical | Expected output |
|---------|-----------|-----------|-----------------|
| Automating the whole process | Build an end-to-end seasonal processing script. | Assemble the workflow into a scripted operational chain. | Automated seasonal processing script. |
| Prototype climate-to-VECTRI operational workflow | Connect all modules into one repeatable operational system. | Run the prototype chain with one sample case. | Prototype climate-to-VECTRI workflow. |
| Bulletin product generation | Turn technical outputs into EMI-ready communication products. | Draft a one-page seasonal malaria bulletin layout. | Bulletin-ready product template. |
| Dashboard development and deployment options | Design a practical dissemination layer for outlook products. | Build a simple dashboard mock-up or prototype page. | Draft dashboard structure. |
| Data management, versioning, and operational roadmap | Ensure that the system is reproducible and sustainable. | Create a minimal reproducibility and version-control checklist. | EMI operational roadmap and maintenance checklist. |
| Group presentations and closing | Consolidate learning and agree on next steps. | Group presentations of the observational pipeline, Belg exercise, JJAS exercise, and deployment concept. | Agreed next-step action points. |

---

## Requirements

!!! warning "Prerequisites"
    - **Intermediate Python scripting** with **Python 3.10+** (pandas, xarray, matplotlib, cartopy, rioxarray, cdsapi, netCDF)
    - **Basic NetCDF/GRIB handling** and familiarity with **climate data** concepts
    - **Personal laptop** (Linux preferred; Windows users should use WSL2 where needed)
    - **VECTRI** (latest version from ICTP) and required dependencies
    - **Jupyter Notebook** and/or **VS Code**

### Software and tools

- Python 3.10+ (Jupyter and/or VS Code)
- VECTRI model (ICTP; compiled with required dependencies)
- Linux/Unix environment (native or WSL2)
- NetCDF utilities and climate data APIs as used in exercises (e.g. CDS)

### Core datasets for seasonal exercises

- **Observed rainfall:** **[CHIRPS](scripts/download_chirps.py)** daily rainfall.  
- **Observed temperature:** **[ERA5-Land](scripts/download_era5-land-temp.py)** or **[CHIRTS](scripts/download_chirts.py)** daily temperature.  
- **Seasonal forecasts:** **C3S** daily multi-model seasonal forecast products from ECMWF, UK Met Office, Météo-France, DWD, CMCC, NCEP, ECCC, JMA, and BOM (see also **[C3S seasonal scripts](scripts/download_c3s_seasonal_precip_ensmean_daily.py)** and related lesson materials).

### Additional reference datasets (site materials)

The lesson site also includes download helpers and documentation for many other products (ARC2, TAMSAT, GFS, HRES, S2S, CMIP6, WorldPop, HWSD, etc.)—use these as needed beyond the core seasonal outlook exercises.

--- 

## Facilitators


<div class="facilitators-grid">
  <div class="facilitator-card">
    <h3>Dr. Bode Gbobaniyi</h3>
    <p class="affiliation">Swedish Meteorological and Hydrological Institute (SMHI)</p>
  </div>

  <div class="facilitator-card">
    <h3>Dr. Teferi Demissie</h3>
    <p class="affiliation">International Livestock Research Institute (ILRI)</p>
   </div>
  <div class="facilitator-card">
    <h3>Yonas Mersha</h3>
    <p class="affiliation">International Livestock Research Institute (ILRI)</p>
  </div>
  
  <!-- <div class="facilitator-card">
    <h3>Dr. Alemayehu Mengesha</h3>
    <p class="affiliation">Addis Ababa University (AAU)</p>
  </div>   -->
</div>

---

## Interactive Learning with Binder

Experience hands-on learning with our interactive Jupyter notebooks! No installation required - just click and start coding.

<div class="binder-section">
  <div class="binder-content">
    <a href="https://mybinder.org/v2/gh/YonSci/vectri-mkdocs/main" target="_blank" rel="noopener" class="binder-button">
      <img src="https://mybinder.org/badge_logo.svg" alt="Launch Binder" />
      <span>Launch Interactive Environment</span>
    </a>
    <p class="binder-description">
      Includes all lessons, sample climate data, and pre-configured Python environment.
    </p>
  </div>
  
  <div class="binder-info">
    <h4>💡 What is Binder?</h4>
    <p>
      A free service that turns our GitHub repository into a live, interactive Jupyter environment. 
      Perfect for following along with lessons or experimenting with code!
    </p>
  </div>
</div>

---

## 💬 Real-Time Collaboration

Join our dedicated real-time collaborative space for Q&A, notes, and discussions during training sessions:

<div class="collaboration-section">
    <!-- https://mensuel.framapad.org/p/sd4kzsefdk-ahvu
    https://etherpad.wikimedia.org/p/zUfnxQWMHmdzQZYnDI8I -->
   <!-- https://rustpad.io/#UsvH7I -->
  <a href="https://etherpad.wikimedia.org/p/zUfnxQWMHmdzQZYnDI8I" target="_blank" rel="noopener" class="collab-button">
    <span class="collab-icon">🚀</span>
    <span class="collab-text">Join Training Pad</span>
  </a>
</div>

For more collaboration options, visit our [full collaboration guide](collaboration.md).

---

## Participants List 

| No. | Name              | Department/Desk | Email                       |
|-----|-------------------|-----------------|-----------------------------|
| 1   | Tarekgn Abera     | ISOMS           | tatarish59@gmail.com        |
| 2   | Desalegn Tarekgn  | Health Met      | desalegntarekegn@gmail.com  |
| 3   | Ayalew Tassew     | HealthMet       | ayalewtasew8@gmail.com      |
| 4   | Tamirat Yohannes  | Hydromet        | yohannestamirat81@gmail.com |
| 5   | Alemu Gamini      | Hydro met       | alemugamini@gmail.com       |
| 6   | Kidus Belay       | Agromet         | kibe_302001@yahoo.com       |
| 7   | Yimer Assefa      | Agromet         | yimera649@gmail.com         |
| 8   | Gebremariam Adane | Healthmet       | gebremariamadane@gmail.com  |
| 9   | Sintayhu Tewabe   | Agomet          | santazewdu18@gmail.com      |
| 10  | Chaka Natai       | Halthmet        | chakanatae832@gmail.com     |
| 11  | Rahele Yirdaw     | MFEW            | rahelyirdaw21@gmail.com     |

---

<div class="qr-code-section" style="text-align: center; margin: 1.5rem 0; padding: 1rem; background: linear-gradient(135deg, #f5f7fa 0%, #e4e8ec 100%); border-radius: 8px; max-width: 400px; margin-left: auto; margin-right: auto;">
  <h4 style="margin-bottom: 0.75rem; color: #1a237e; font-size: 1rem;">📱 Scan to Access Workshop Materials</h4>
  <img src="https://api.qrserver.com/v1/create-qr-code/?color=000000&bgcolor=FFFFFF&data=https%3A%2F%2Fvectri-seasonal.netlify.app%2F&qzone=1&margin=0&size=400x400&ecc=L" alt="QR Code - VECTRI Workshop" style="border-radius: 6px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <p style="margin-top: 0.75rem; font-size: 0.8rem; color: #555; margin-bottom: 0.25rem;">
    <a href="https://vectri-seasonal.netlify.app/" target="_blank" style="color: #1565c0; text-decoration: none; font-weight: 500;">
      vectri-seasonal.netlify.app
    </a>
  </p>
  <p style="font-size: 0.75rem; color: #777; margin: 0;">
    Access on mobile device
  </p>
</div>

---

## Contact

<div style="background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); border-left: 4px solid #1a237e; border-radius: 8px; padding: 1.5rem; margin: 1.5rem 0; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">
  <p style="margin: 0 0 1rem 0; color: #555; font-size: 0.95rem;">
    For inquiries about this workshop, please contact:
  </p>
  <div style="display: flex; align-items: flex-start; gap: 1.5rem; flex-wrap: wrap;">
    <div style="flex-shrink: 0;">
      <img src="assets/img/profile-photo.jpeg" alt="Yonas Mersha" style="width: 100px; height: 100px; border-radius: 50%; object-fit: cover; border: 3px solid #1a237e; box-shadow: 0 2px 8px rgba(0,0,0,0.15);" />
    </div>
    <div style="flex: 1; min-width: 250px;">
      <h3 style="margin: 0 0 0.5rem 0; color: #1a237e; font-size: 1.25rem; font-weight: 600;">
        Yonas Mersha
      </h3>
      <p style="margin: 0 0 0.75rem 0; color: #666; font-size: 0.9rem; line-height: 1.5;">
        <strong>Hydro-Climate Modelling and AI Expert</strong><br>
        International Livestock Research Institute (ILRI)
      </p>
      <div style="display: flex; flex-direction: column; gap: 0.5rem; margin-top: 0.75rem;">
        <p style="margin: 0; font-size: 0.95rem;">
          <a href="mailto:Y.Mersha@cgiar.org" style="color: #1565c0; text-decoration: none; font-weight: 500; display: inline-flex; align-items: center; gap: 0.5rem;">
            <span>📧</span>
            <span>Y.Mersha@cgiar.org</span> 
          </a>
        </p>
        <div style="display: flex; flex-wrap: wrap; gap: 1rem; margin-top: 0.5rem;">
          <a href="https://www.linkedin.com/in/yonas-mersha-baab561b5/" target="_blank" rel="noopener" style="color: #0077b5; text-decoration: none; font-weight: 500; display: inline-flex; align-items: center; gap: 0.4rem; font-size: 0.9rem;">
            <span>💼</span>
            <span>LinkedIn</span>
          </a>
          <a href="https://github.com/YonSci" target="_blank" rel="noopener" style="color: #333; text-decoration: none; font-weight: 500; display: inline-flex; align-items: center; gap: 0.4rem; font-size: 0.9rem;">
            <span>💻</span>
            <span>GitHub</span>
          </a>
          <a href="https://medium.com/@yonas.mersha14" target="_blank" rel="noopener" style="color: #00ab6c; text-decoration: none; font-weight: 500; display: inline-flex; align-items: center; gap: 0.4rem; font-size: 0.9rem;">
            <span>✍️</span>
            <span>Medium</span>
          </a>
        </div>
      </div>
    </div>
  </div>
</div>

---