# AMSS 2027: Integrating Marine Biodiversity (OBIS), eDNA (ODE), & Satellite Ocean Data (ERDDAP)

Repository for the **Alaska Marine Science Symposium (AMSS) 2027** code training workshop (**Monday, January 25, 2027, 9:00 AM – 12:00 PM AKST**).

* **Live Website:** <https://marinednadude.github.io/amss-2027-obis-erddap-workshop/>
* **Organizers:** Luke Thompson (NOAA AOML / NGI), Sean McAllister (NOAA PMEL / CICOES), and Zack Gold (NOAA PMEL)

## Tutorials Included (Grouped Under the Top `Tutorials` Dropdown Menu)

1. **Pacific Cod + MUR SST (R Tidyverse):** `tutorial/pacific-cod-obis-sst.qmd`
2. **Pacific Cod + MUR SST (Python / Google Colab):** `tutorial/pacific-cod-obis-sst-python.ipynb` *(Zero-install Google Colab notebook modeled on the ODE + OBIS module)*
3. **Walrus + NSIDC Sea Ice Concentration (R Tidyverse):** `tutorial/walrus-obis-sea-ice.qmd`
4. **Bearded Seal + NSIDC Sea Ice Concentration (R Tidyverse):** `tutorial/bearded-seal-obis-sea-ice.qmd`
5. **ODE eDNA Species Calls vs. OBIS Distributions (Python / Google Colab):** `tutorial/ode-obis-edna-distribution.ipynb` *(Contributed by Luke Thompson, updated with Colab-safe CartoDB / Esri Ocean Folium basemaps)*

## Optional Local Notebook Pre-Execution

To execute `tutorial/pacific-cod-obis-sst-python.ipynb` locally on your Mac so all live tables, interactive Folium maps, and 300-DPI Matplotlib plots are embedded inside the `.ipynb` on the website without hitting ERDDAP IP blocks on GitHub Actions:

```bash
python scripts/execute_notebooks_locally.py
```

Then commit the updated `.ipynb` in **GitHub Desktop** and click **Push origin**.
