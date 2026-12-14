# Data management

## Reading and viewing list

 - Start by watching a 2016 data management seminar (in [English](https://doi.org/10.60527/4tj1-fh40) or [French](https://doi.org/10.60527/99z0-hv48)) by the CNRS' _Institut de l'Information Scientifique et Technique_ (INIST). It lasts for about 40 minutes so make sure to grab a confortable seat. Note that, if needed, the annotated slides corresponding to the presentation are available [here](https://www.inist.fr/wp-content/uploads/2026/04/Webinaire_PrincipesFAIR-CycleDeVie_2026.pdf) (French only).

 - Next read about data formats relevant for geoscience in this [short lecture](https://earth-env-data-science.github.io/lectures/data.html). It's ok if the first part of this lecture (about numerical bits) remains a bit obscure to you.

 - Read more specifically about the NetCDF data format [here](https://casrai.org/guides/netcdf), which is very common in geoscience. Also read [this introduction to the CF conventions for NetCDF files](https://casrai.org/guides/cf-conventions).

 - To get some exposure to a trustworthy institutional long-term data storage provider, read the [Data Terra FAQ](https://www.data-terra.org/foire-aux-questions/).

## The FAIR principles

Although not perfect, FAIR principles provide a basis for increasing the reproducibility of your research. They encourage you to make your data:
 - Findable (datasets are indexed, have persistent identifiers, have metadata, ...)
 - Accessible (trustworthy long-term storage, open transfer protocols, ...)
 - Interoperable (open formats, conventions and standards, ...)
 - Reusable (open license, complete description, ...)

## Data formats for the geoscience

> [!IMPORTANT]
> This list is not exhaustive.

ASCII/text files can contain arbitrary data in a human-readable format. In Python:
 - [Python tutorial on reading and writing files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
 - [Function `loadtxt` of the `numpy` package](https://numpy.org/doc/stable/reference/generated/numpy.loadtxt.html)

CSV files, a sub-category of text files, typically represent tabular data. In Python:
 - [Module `csv` of the standard library](https://docs.python.org/3/library/csv.html)
 - [Function `read_csv` of the `pandas` package](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.read_csv.html)

Excel files are typically not recommended for publishing data because Excel is a proprietary format that may change arbitrarily at any point of time. In Python:
 - [Function `read_excel` of the `pandas` package](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.read_excel.html)

NetCDF files contain structured array-like data in binary format. These are very common  in model-based geoscience. In Python:
 - [The NetCDF4 package](https://unidata.github.io/netcdf4-python/)
 - [The Xarray package](https://docs.xarray.dev/en/stable/user-guide/io.html#io-netcdf)

Shapefiles contain geospatial data in the form of points, lines, and polygons, and associated metadata. The specification is developped by [ESRI, a private company](https://www.esri.com/en-us/home) but is mostly open. In Python:
 - [The GeoPandas package](https://geopandas.org/en/stable/index.html)

## Long term storage

A number of French and European programs provide long-term, reliable, and indexable data storage facilities. Some of them are listed below. These are preferable to commercial alternatives, which terms of use might restict the use of data or might change at any time.

### Generic

 - [Zenodo](https://zenodo.org/)

 - [recherche.data.gouv.fr](https://recherche.data.gouv.fr/en)

### Domain-specific

 - [data-terra](https://www.data-terra.org/) and its domain-specific services, for instance:
   * [ODATIS](https://www.odatis-ocean.fr/) for the ocean
   * [AERIS](https://www.aeris-data.fr/) for the atmosphere
   * [THEIA](https://www.theia-land.fr/) for continental surfaces, including glaciers

## Other resources

 - [The original publication of the FAIR principles](https://doi.org/10.1038/sdata.2016.18)

 - A [checklist](https://guides.library.cmu.edu/researchdatamanagement/FAIR_principles#checklist) to help you make your data more FAIR

 - The [reference document](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html) for the most recent CF conventions (v1.13) at the time of writing this document
