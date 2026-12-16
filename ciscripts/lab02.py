"""Script to check answers of lab 02 of OpenReproLab 2026-2027.

Copyright (C) Institut des Géosciences de l'Environnement, Grenoble.

This program is free software: you can redistribute it and/or modify it under
the terms of the GNU General Public License as published by the Free Software
Foundation, version 3.

This program is distributed in the hope that it will be useful, but WITHOUT ANY
WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with
this program. If not, see <https://www.gnu.org/licenses/>.

"""

import os
import tempfile

import netCDF4
import numpy as np
import orlcitools
import pandas as pd
import xarray as xr

dir_repo = orlcitools.path_of_repo()
dir_lab = os.path.join(dir_repo, "labs", "02_data-management")

VerifiedResult = orlcitools.VerifiedResult
verifiers = []


# ------------------------------------ #
# Questionnaire on the FAIR principles #
# ------------------------------------ #


correct_answers = [
    (
        [0, 1, 2, 3, 4, 5],
        ("Go check https://doi.org/10.1038/sdata.2016.18"),
    ),
    (
        [1],  # F of FAIR
        ("Go check https://www.gofair.foundation/fair-principles"),
    ),
    (
        [2],  # A of FAIR
        ("Go check https://www.gofair.foundation/fair-principles"),
    ),
    (
        [0],  # I of FAIR
        ("Go check https://www.gofair.foundation/fair-principles"),
    ),
    (
        [2],  # R of FAIR
        ("Go check https://www.gofair.foundation/fair-principles"),
    ),
    (
        [1, 2, 3],  # Findability
        (
            "Findability involves having a unique way to indentify the "
            "dataset, including in the metadata, and to be able to explore "
            "metadata via a search engine"
        ),
    ),
    (
        [0, 1],  # Accessibility
        (
            "Accessibility involves being able to use standard and open "
            "transfer protocols to access the data. Long-term access to the "
            "data (or at the very least to the metadata) is also important. "
            "Making a dataset available upon request to the corresponding "
            "author(s) of a paper is not a good accessibility technique."
        ),
    ),
    (
        [0, 1, 4, 5],  # Interoperability
        (
            "Interoperable data can be used and combined with other data, "
            "and can be manipulated natively by a variety of software. "
            "Software can rely on embedded metadata (such as variable names "
            "that follow CF conventions) to manipulate the data."
        ),
    ),
    (
        [1, 2],  # Reusability
        (
            "In order to use a dataset, other users need to know what they "
            "legally may or may not do with the dataset. They also need to "
            "be able to properly attribute authorship."
        ),
    ),
    (
        [0, 1, 2, 3, 4, 5],
        (
            "To be reusable, datasets need to be thoroughly and clearly "
            "described, including how they were created, to increase "
            "transparency and trust. Datasets must also be licensed with "
            "a licence that permits reuse."
        ),
    ),
]

verifiers.append(
    orlcitools.Verifier(
        "Questionnaire on FAIR principles",
        orlcitools.Questionnaire(
            os.path.join(dir_lab, "questionnaire-on-fair.md"), correct_answers
        ),
    )
)


# -------------------------- #
# Validation of the notebook #
# -------------------------- #

filepath_txt = os.path.join(dir_lab, "data", "precipitation_gm2s.txt")
filepath_csv = os.path.join(
    dir_lab, "data", "precipitation-and-temperature_gm2s.csv"
)
filepath_netcdf = os.path.join(dir_lab, "data", "temperature-and-pressure.nc")

# Make sure that no data file has been committed
msg = 'Data file "%s" was found but it was expected to be absent.'
fcts = []
for path in (filepath_txt, filepath_csv, filepath_netcdf):
    if os.path.exists(path):
        outcome = VerifiedResult(False, msg % path)
    else:
        outcome = VerifiedResult(True, None)
    fcts.append(lambda outcome=outcome: outcome)
verifiers.append(orlcitools.Verifier("No data file should be committed", fcts))

# Parse the code out of the notebook
filepath_notebook = os.path.join(dir_lab, "data-format-and-FAIRness.ipynb")
try:
    notebook = orlcitools.parse_jupyter_notebook(filepath_notebook)
except Exception as e:
    notebook = {"code": [], "printed": []}
    msg = f'The notebook could not be parsed. The error was: "{e}".'
    outcome = VerifiedResult(False, msg)
else:
    outcome = VerifiedResult(True, None)
verifiers.append(
    orlcitools.Verifier(
        "Parsing the Python code out of the notebook",
        lambda outcome=outcome: outcome,
    )
)

# Run the code from the notebook
with tempfile.NamedTemporaryFile(dir=dir_lab, delete_on_close=False) as f:
    f.write(("\n".join(notebook["code"])).encode("utf-8"))
    f.write(b"\n")
    f.close()
    try:
        stdout = orlcitools.run_stdout(["python", f.name], cwd=dir_lab)
    except:
        msg = "An error occurred when running the notebook's Python code."
        outcome = VerifiedResult(False, msg)
        stdout = ""
    else:
        outcome = VerifiedResult(True, None)

verifiers.append(
    orlcitools.Verifier(
        "Running the notebook's Python code",
        lambda outcome=outcome: outcome,
    )
)


def look_for_output(line):
    """Look for given line in the notebook's output.

    This function looks in two places:
     - the text output found directly in the notebook.
     - the text output obtained from running the notebook's code.

    Parameters
    ----------
    line: str
        The line to search in the output.

    Returns
    -------
    VerifiedResult
        The outcome of the verification.

    """
    strip = line.strip()
    in_notebook = strip in [line_.strip() for line_ in notebook["printed"]]
    in_rerun = strip in [line_.strip() for line_ in stdout]
    if in_notebook and in_rerun:
        msg = None
    elif not in_notebook and not in_rerun:
        msg = (
            "The expected output was not found in the notebook and could "
            "not be reproduced by running the code."
        )
    elif not in_rerun:
        msg = (
            "The expected output was found in the notebook but could "
            "not be reproduced by running the code."
        )
    else:
        msg = (
            "The expected output was not found in the notebook but could "
            "be reproduced by running the code."
        )
    return VerifiedResult(msg is None, msg)


# Manipulation of plain text data with Python intrinsic facilities
verifiers.append(
    orlcitools.Verifier(
        "Plain text data format: print 4th line",
        lambda: look_for_output(
            "Fourth line = 0.0 -84.74238586425781 1.0410851700726198e-06"
        ),
    )
)

# Manipulation of plain text data with numpy
verifiers.append(
    orlcitools.Verifier(
        "Plain text format using numpy: print 4th latitude",
        lambda: look_for_output("Fourth latitude = -84.74239"),
    )
)


# Writing plain text data with numpy
def verifier_text_file():
    """Verifier function for the text file written with numpy."""
    try:
        array = np.loadtxt(filepath_txt)
    except:
        return VerifiedResult(
            False, f'Text file "{filepath_csv}" could not be opened.'
        )
    try:
        ok = array.shape == (32768, 3)
        ok = ok and f"{array[:, 0].mean():0.3f}" == "179.297"
        ok = ok and f"{array[:, 0].std():0.2f}" == "103.92"
        ok = ok and f"{array[:, 1].mean():0.3f}" == "0.000"
        ok = ok and f"{array[:, 1].std():0.2f}" == "51.76"
        ok = ok and f"{array[:, 2].mean():0.3e}" == "2.726e-02"
        ok = ok and f"{array[:, 2].std():0.3e}" == "2.892e-02"
    except:
        ok = False
    if not ok:
        return VerifiedResult(
            False, "Text file exists but its content is incorrect."
        )
    else:
        return VerifiedResult(True, None)


verifiers.append(
    orlcitools.Verifier(
        "Writing plain text data with numpy", verifier_text_file
    )
)

# Writing CSV data with pandas


def verifier_csv_file():
    """Verifier function for the CSV file written with pandas."""
    try:
        df = pd.read_csv(filepath_csv)
    except:
        return VerifiedResult(
            False, f'CSV file "{filepath_csv}" could not be opened.'
        )
    try:
        ok = len(df.index) == 32768
        ok = ok and f"{df.longitude.mean():0.3f}" == "179.297"
        ok = ok and f"{df.longitude.std():0.2f}" == "103.92"
        ok = ok and f"{df.latitude.mean():0.3f}" == "0.000"
        ok = ok and f"{df.latitude.std():0.2f}" == "51.76"
        ok = ok and f"{df.precip_kgm2s.mean():0.3e}" == "2.726e-05"
        ok = ok and f"{df.precip_kgm2s.std():0.3e}" == "2.892e-05"
        ok = ok and f"{df.temperature_k.mean():0.3f}" == "278.642"
        ok = ok and f"{df.temperature_k.std():0.3f}" == "21.928"
        ok = ok and f"{df.precip_gm2s.mean():0.3e}" == "2.726e-02"
        ok = ok and f"{df.precip_gm2s.std():0.3e}" == "2.892e-02"
    except:
        ok = False
    if not ok:
        return VerifiedResult(
            False, "CSV file exists but its content is incorrect."
        )
    else:
        return VerifiedResult(True, None)


verifiers.append(
    orlcitools.Verifier("Writing CSV data with pandas", verifier_csv_file)
)


# Reading NetCDF files and interpolation
verifiers.append(
    orlcitools.Verifier(
        "Reading NetCDF files (straight-forward temperature)",
        lambda: look_for_output("sel_temperature = 251.41"),
    )
)
verifiers.append(
    orlcitools.Verifier(
        "Reading NetCDF files (interpolated temperature)",
        lambda: look_for_output("interp_temperature = 253.24"),
    )
)
verifiers.append(
    orlcitools.Verifier(
        "Reading NetCDF files (maximum windspeed)",
        lambda: look_for_output("max_windspeed = 63.26"),
    )
)

# Creating a CF-compliant NetCDF file


def verifier_create_netcdf():
    """Verifier function for the part where we create a NetCDF file."""
    try:
        ds = netCDF4.Dataset(filepath_netcdf)
    except:
        return VerifiedResult(
            False, f'Could not open file "{filepath_netcdf}".'
        )

    # Check the dimensions
    expected_dims = {
        "time": 50,
        "lon": 61,
        "lat": 31,
    }
    ndims = len(ds.dimensions)
    if ndims != len(expected_dims):
        return VerifiedResult(
            False,
            (
                f"The file should have {len(expected_dims)} dimensions, "
                f"but it has {ndims}."
            ),
        )
    for name, value in expected_dims.items():
        if name not in ds.dimensions:
            return VerifiedResult(
                False, f'Dimension "{name}" expected but not found.'
            )
        if ds.dimensions[name].size != value:
            return VerifiedResult(
                False, f'Incorrect value for dimension "{name}".'
            )

    # Check the variables, their dimensions, and attributes
    expected_vars = {
        "time": [("time",), None, None],
        "lon": [("lon",), "longitude", "degrees_east"],
        "lat": [("lat",), "latitude", "degrees_north"],
        "temperature": [("time", "lon", "lat"), "air_temperature", "K"],
        "pressure": [("time", "lon", "lat"), "air_pressure", "hPa"],
    }
    nvars = len(ds.variables)
    if nvars != len(expected_vars):
        return VerifiedResult(
            False,
            (
                f"The file should have {len(expected_vars)} variables, "
                f"but it has {nvars}."
            ),
        )
    for varname, info in expected_vars.items():
        dims, stdname, units = info
        # Variable if present
        if varname not in ds.variables:
            return VerifiedResult(
                False, f'Variable "{varname}" expected but not found.'
            )
        v = ds.variables[varname]
        # Variable has correct dimensions
        if v.dimensions != dims:
            return VerifiedResult(
                False, f'Incorrect dimensions for variable "{varname}".'
            )
        # Variable has correct standard name
        if stdname is not None:
            if "standard_name" not in v.ncattrs():
                return VerifiedResult(
                    False,
                    (
                        'Attribute "standard_name" is missing '
                        f'for variable "{varname}".'
                    ),
                )
            if v.standard_name != stdname:
                return VerifiedResult(
                    False,
                    (
                        'Attribute "standard_name" is incorrect '
                        f'for variable "{varname}".'
                    ),
                )
        # Variable has correct units
        if units is not None:
            if "units" not in v.ncattrs():
                return VerifiedResult(
                    False,
                    (
                        'Attribute "units" is missing '
                        f'for variable "{varname}".'
                    ),
                )
            if v.units != units:
                return VerifiedResult(
                    False,
                    (
                        'Attribute "units" is incorrect '
                        f'for variable "{varname}".'
                    ),
                )

    # Check the variables' values
    # --> time
    v = ds.variables["time"]
    if "units" not in v.ncattrs() or "calendar" not in v.ncattrs():
        return VerifiedResult(
            False,
            (
                'Missing "units" and/or "calendar" attribute(s) '
                'for variable "time".'
            ),
        )
    f = "%Y-%m-%d %H:%M:%S"
    try:
        with xr.open_dataset(filepath_netcdf) as ds_xr:
            times_from_file = [
                str(t).removesuffix(".000000000").replace("T", " ")
                for t in ds_xr.time.values
            ]
    except Exception as e:
        return VerifiedResult(
            False, f'Could not get time data from the file. Error: "{e}"'
        )
    times = [t.strftime(f) for t in pd.date_range("2018-12-17", periods=50)]
    if any(np.array(times_from_file) != np.array(times)):
        return VerifiedResult(False, "Incorrect time values.")
    # --> lon
    if np.any(ds.variables["lon"] != np.linspace(-120, -60, 61)):
        return VerifiedResult(False, "Incorrect longitude values.")
    # --> lat
    if np.any(ds.variables["lat"] != np.linspace(25, 55, 31)):
        return VerifiedResult(False, "Incorrect latitude values.")
    # --> air temperature and temperature (given the large number of random
    #     values, we expect the mean and standard deviations to be within 5% of
    #     the nominal value)
    tol = 0.05
    v = ds.variables["temperature"]
    if abs(np.mean(v) - 283) > tol * 283 or abs(np.std(v) - 5) > tol * 5:
        return VerifiedResult(False, "Bad temperature values.")
    v = ds.variables["pressure"]
    if abs(np.mean(v) - 10000) > tol * 10000 or abs(np.std(v) - 10) > tol * 10:
        return VerifiedResult(False, "Bad pressure values.")

    # If we reach this point, then the file successfully passes of the checks
    try:
        ds.close()
    except:
        pass
    return VerifiedResult(True, None)


verifiers.append(
    orlcitools.Verifier(
        "Creating a CF-compliant NetCDF file", verifier_create_netcdf
    )
)

# ---------------------------- #
# Run checks on the entire lab #
# ---------------------------- #


if __name__ == "__main__":
    orlcitools.verify_lab(verifiers)
