# WASP-2b: Exoplanet Transit Analysis

MIT | Observational Techniques of Optical Astronomy (8.287/12.410), Fall 2023

Course Instructors: Michael J. Person, Richard Teague, Artem Burdanov, and Jane Abbott

## Scientific Background

When a planet passes in front of its host star, it blocks a fraction of the star's light, causing a temporary decrease in its observed brightness. By measuring this decrease, known as a transit, astronomers can detect exoplanets and estimate their sizes.

Hot Jupiters are particularly suitable for transit observations because their large sizes produce relatively deep transits and their short orbital periods make transits frequent. The goal of this project was to independently detect the transit of the known hot Jupiter WASP-2b and estimate its radius using ground-based telescope observations.

## My Contributions

I collected observations of WASP-2b using a 14-inch telescope at MIT's Wallace Astrophysical Observatory. I calibrated the images and performed differential photometry using AstroImageJ, selecting five other stars in the field to account for atmospheric variations in brightness.

I analyzed the light curves, removed statistical outliers, and used signal-to-noise ratios to identify reliable portions of the data. I noticed that the data became noisier as the night progressed. To investigate whether this was related to the planetary transit or caused by observing conditions, I compared the light curve of the WASP-2 star with those of the other stars in the field.

I used statistical tests to assess the significance of the transit detection and calculated the transit depth and radius of the planet, along with their uncertainties.

## Key Findings

In my observations, the light curves of the other stars also became noisier as the night progressed, supporting the interpretation that clouds were responsible for the decrease in data quality.

I detected the beginning of WASP-2b's transit but could not reliably detect its end. I estimated a transit depth of 11.9 parts per thousand and a planetary radius of 0.886 Jupiter radii, compared with the published radius of 1.04 Jupiter radii.

Given the poor observing conditions and the simplifying assumptions in my calculations, I considered my radius estimate inconclusive and recommended observing multiple transits under clearer conditions.

Project Report: [WASP-2b: Exoplanet Confirmation and Radius Calculation (2023)](https://drive.google.com/file/d/1TXt6a0nx_rRW4ns32DK_tSTmZJxkDXH2/view)

## Data Availability

The photometry measurements exported from AstroImageJ are included in this repository as a [CSV file](WASP-2b%20data%20-%20Table.xls.csv). The notebook can be run using this dataset without requiring the original telescope images.

See the [notebook](wasp_2b_transit_analysis.ipynb) for a detailed walkthrough of my analysis and the project report for more details on the observations and image calibration.
