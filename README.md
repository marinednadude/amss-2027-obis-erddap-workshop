# AMSS 2027: Integrating Marine Biodiversity (OBIS) & Satellite Ocean Data (ERDDAP)

Repository for the **Alaska Marine Science Symposium (AMSS) 2027** code training workshop (**Monday, January 25, 2027, 9:00 AM – 12:00 PM AKST**).

* **Live Website:** <https://marinednadude.github.io/amss-2027-obis-erddap-workshop/>
* **Organizers:** Luke Thompson (NOAA AOML / NGI), Sean McAllister (NOAA PMEL / CICOES), and Zack Gold (NOAA PMEL)

## Vignettes Included (Separate Website Tabs)

1. **Pacific Cod + MUR SST (R Tidyverse):** `tutorial/pacific-cod-obis-sst.qmd`
2. **Pacific Cod + MUR SST (Python):** `tutorial/pacific-cod-obis-sst-python.qmd`
3. **Walrus + NSIDC Sea Ice Concentration (R Tidyverse):** `tutorial/walrus-obis-sea-ice.qmd`
4. **Bearded Seal + NSIDC Sea Ice Concentration (R Tidyverse):** `tutorial/bearded-seal-obis-sea-ice.qmd`

## Deploying via GitHub Desktop on macOS

1. Unzip `amss-2027-obis-erddap-workshop.zip` and copy its contents into your local `amss-2027-obis-erddap-workshop` folder (or open the folder directly in **GitHub Desktop → File → Add Local Repository...**).
2. Notice `_quarto.yml` sets `execute: freeze: auto` and `eval: false` at the project level so **GitHub Actions builds and deploys the website in ~25 seconds without failing on missing R/C++ spatial libraries or NOAA ERDDAP IP blocklists (HTTP 403)**.
3. *(Optional — Pre-compute & Freeze Figures Locally)*: If you want live output plots embedded in the website before pushing, change `eval: false` to `eval: true` in `_quarto.yml`, run `quarto render` in your Mac Terminal (which executes R/Python from your local IP and saves the rendered outputs into `_freeze/`), then commit `_freeze/` alongside the rest of the files in GitHub Desktop!
4. Commit to `main` and click **Push origin** in GitHub Desktop.
