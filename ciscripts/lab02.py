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
import sys

import orlcitools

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
        [1],
        ("Go check https://www.gofair.foundation/fair-principles"),
    ),
    (
        [2],
        ("Go check https://www.gofair.foundation/fair-principles"),
    ),
    (
        [0],
        ("Go check https://www.gofair.foundation/fair-principles"),
    ),
    (
        [2],
        ("Go check https://www.gofair.foundation/fair-principles"),
    ),
    (
        [1, 2, 4],
        (
            "Interoperable data can be used and combined with other data, "
            "and can be manipulated natively by a variety of software."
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


# ---------------------------- #
# Run checks on the entire lab #
# ---------------------------- #


if __name__ == "__main__":
    orlcitools.verify_lab(verifiers)
