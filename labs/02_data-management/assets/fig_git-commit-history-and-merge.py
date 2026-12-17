"""Script that creates graphs to explain Git branching and merging.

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

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# --------------------------------------- #
# Position and size of graphical elements #
# --------------------------------------- #

fig_width = 4
fig_height = 6

box_width = 0.4
box_height = 0.155
box_pad = 0.02

dx = 0.7
dy = 0.25

y_start = 0.9

main_x = 0.0
sarah_x = -dx
karim_x = dx

main_colour = "#4CAF50"
sarah_colour = "#2196F3"
sarah_colour_merged = "#00CED1"
karim_colour = "#FF9800"

prm_connection_line = {
    "linewidth": 2,
    "alpha": 0.7,
    "zorder": 1,
}

prm_branch_label = {
    "ha": "center",
    "va": "center",
    "fontsize": 10,
    "fontweight": "bold",
}


# ------------------------- #
# Definition of the commits #
# ------------------------- #

commits = [
    # main branch commits
    (main_x, y_start, "Create\nOpenReproLab\nrepo", main_colour),
    (main_x, y_start - dy, "Develop lab 01", main_colour),
    (main_x, y_start - 2 * dy, "Finalize lab 01", main_colour),
    (main_x, y_start - 3 * dy, "Start\ndeveloping\nlab 02", main_colour),
    (main_x, y_start - 4 * dy, "Develop lab 02\nsome more", main_colour),
    (main_x, y_start - 5 * dy, "More work\non lab 02", main_colour),
    (main_x, y_start - 6 * dy, "Yet more work\n on lab 02", main_colour),
    (main_x, y_start - 7 * dy, "Finalize lab 02", main_colour),
    # Sarah's commits
    (sarah_x, y_start - 3 * dy, "Commit\nhello-world.txt", sarah_colour),
    (sarah_x, y_start - 4 * dy, "Solve almost\neverything", sarah_colour),
    (sarah_x, y_start - 5 * dy, "Finish lab 01", sarah_colour),
    # Karim's commits
    (karim_x, y_start - 3 * dy, "Start with\nthe quizz", karim_colour),
    (karim_x, y_start - 4 * dy, "Finish lab 01", karim_colour),
    # Sarah's merge commit
    (sarah_x, y_start - 6 * dy, "Merge\nmain branch", sarah_colour_merged),
    # Sarah's work on lab 2
    (sarah_x, y_start - 7 * dy, "Start solving\nlab 02", sarah_colour),
]

for i_case in range(3):
    # ------------------ #
    # Prepare the figure #
    # ------------------ #

    fig, ax = plt.subplots(figsize=(fig_width, fig_height))
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.axis("off")

    # -------------------------------------- #
    # Draw the commits as rounded rectangles #
    # -------------------------------------- #

    for x, y, msg, colour in commits[: len(commits) - 2 + i_case]:
        rect = FancyBboxPatch(
            (x - box_width / 2, y - box_height / 2),
            box_width,
            box_height,
            boxstyle=f"round,pad={box_pad}",
            facecolor=colour,
            edgecolor="black",
            linewidth=0.8,
            alpha=1,
            zorder=2,
        )
        ax.add_patch(rect)
        ax.text(
            x,
            y,
            msg,
            ha="center",
            va="center",
            fontsize=6,
            fontweight="bold",
            color="white",
        )

    # ------------------------------------- #
    # Draw connecting lines between commits #
    # ------------------------------------- #

    # Main branch
    main_y_positions = [c[1] for c in commits if c[3] == main_colour]
    ax.plot(
        [main_x, main_x],
        [main_y_positions[0], main_y_positions[-1]],
        color=main_colour,
        **prm_connection_line,
    )

    # Sarah's branch
    branch_y = main_y_positions[2]
    ax.plot(
        [main_x, sarah_x, sarah_x],
        [branch_y, branch_y, main_y_positions[5 + i_case]],
        color=sarah_colour,
        **prm_connection_line,
    )

    # Karim's branch
    ax.plot(
        [main_x, karim_x, karim_x],
        [branch_y, branch_y, main_y_positions[4]],
        color=karim_colour,
        **prm_connection_line,
    )

    # ----------------- #
    # Add branch labels #
    # ----------------- #

    label_y = y_start + 0.15
    ax.text(
        main_x,
        label_y,
        "main",
        ha="center",
        va="center",
        fontsize=10,
        fontweight="bold",
        color=main_colour,
    )
    label_y -= 1.45 * (box_height + dy)
    ax.text(
        sarah_x,
        label_y,
        "user/sarah",
        color=sarah_colour,
        **prm_branch_label,
    )
    ax.text(
        karim_x,
        label_y,
        "user/karim",
        color=karim_colour,
        **prm_branch_label,
    )

    # ------------------------------------------- #
    # Add special annotation for the merge commit #
    # ------------------------------------------- #

    if i_case == 1:
        plt.annotate(
            "",
            [0.26, 0.16],
            [0.385, 0.08],
            xycoords="figure fraction",
            arrowprops={
                "arrowstyle": "->",
                "edgecolor": "r",
                "lw": 1.5,
            },
        )
        plt.text(
            -0.55,
            -0.8,
            'Merge\nbranch "main"\ninto\nbranch "user/sarah"',
            color="r",
            ha="center",
            va="center",
            multialignment="center",
            fontsize=6,
        )

    # ------------------- #
    # Finalize the figure #
    # ------------------- #

    plt.tight_layout()
    plt.savefig(
        f"{__file__[:-3]}_{i_case + 1}.png",
        dpi=300,
        bbox_inches="tight",
        facecolor="white",
    )
    plt.close()
