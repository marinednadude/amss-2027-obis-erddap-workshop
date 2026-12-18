# AMSS 2027: Integrating Marine Biodiversity (OBIS), eDNA (ODE), & Satellite Ocean Data (ERDDAP)

Repository for the **Alaska Marine Science Symposium (AMSS) 2027** code training workshop (**Monday, January 25, 2027, 9:00 AM – 12:00 PM AKST**).

* **Live Website:** <https://marinednadude.github.io/amss-2027-obis-erddap-workshop/>
* **Organizers:** Luke Thompson (NOAA AOML / NGI), Sean McAllister (NOAA PMEL / CICOES), and Zack Gold (NOAA PMEL)

## Tutorials Included (Grouped Under the Top `Tutorials` Dropdown Menu)

1. **Pacific Cod + MUR SST (R Tidyverse):** `tutorial/pacific-cod-obis-sst.qmd`
2. **Pacific Cod + MUR SST (Python Recapitulation):** `tutorial/pacific-cod-obis-sst-python.qmd`
3. **Walrus + NSIDC Sea Ice Concentration (R Tidyverse):** `tutorial/walrus-obis-sea-ice.qmd`
4. **Bearded Seal + NSIDC Sea Ice Concentration (R Tidyverse):** `tutorial/bearded-seal-obis-sea-ice.qmd`
5. **ODE eDNA Species Calls vs. OBIS Distributions (Python / Colab):** `tutorial/ode-obis-edna-distribution.ipynb` *(contributed by Luke Thompson, pre-rendered with interactive Folium maps, depth plots, and permutation tests)*

## Deploying via GitHub Desktop on macOS

1. Unzip `amss-2027-obis-erddap-workshop-updated.zip` and copy its contents into your local `amss-2027-obis-erddap-workshop` repository folder (replacing existing files).
2. Commit to `main` and click **Push origin** in **GitHub Desktop**.
3. Because `_quarto.yml` lists the exact 8 project files under `project: render:` and uses `eval: false` + `freeze: auto`, Quarto renders all `.qmd` vignettes and preserves all embedded interactive outputs/plots inside `tutorial/ode-obis-edna-distribution.ipynb` without hitting ERDDAP IP blocks on GitHub Actions.
