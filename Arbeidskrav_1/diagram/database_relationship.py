import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


fig, ax = plt.subplots(figsize=(11, 8))

# -----------------------------
# Table positions
# -----------------------------

left = 0.15
width = 0.7

top_y = 0.58
top_height = 0.25

bottom_y = 0.12
bottom_height = 0.34


# -----------------------------
# Demographics table
# -----------------------------

top_table = FancyBboxPatch(
    (left, top_y),
    width,
    top_height,
    boxstyle="round,pad=0.01",
    linewidth=2
)

ax.add_patch(top_table)

ax.text(
    0.5, 0.78,
    "demographics",
    ha="center",
    va="center",
    fontsize=18,
    fontweight="bold"
)

ax.plot(
    [left, left + width],
    [0.735, 0.735],
    linewidth=1.5
)

ax.text(0.20, 0.69, "🔑  demographic_id", fontsize=13)
ax.text(0.20, 0.635, "year", fontsize=13)
ax.text(0.20, 0.595, "gender", fontsize=13)


# -----------------------------
# Survey results table
# -----------------------------

bottom_table = FancyBboxPatch(
    (left, bottom_y),
    width,
    bottom_height,
    boxstyle="round,pad=0.01",
    linewidth=2
)

ax.add_patch(bottom_table)

ax.text(
    0.5, 0.405,
    "survey_results",
    ha="center",
    va="center",
    fontsize=18,
    fontweight="bold"
)

ax.plot(
    [left, left + width],
    [0.365, 0.365],
    linewidth=1.5
)

ax.text(0.20, 0.32, "🔑  result_id", fontsize=13)
ax.text(0.20, 0.27, "🔗  demographic_id", fontsize=13)
ax.text(0.20, 0.22, "indicator", fontsize=13)
ax.text(0.20, 0.17, "category", fontsize=13)
ax.text(0.20, 0.125, "percentage", fontsize=13)


# -----------------------------
# Relationship
# -----------------------------

ax.annotate(
    "",
    xy=(0.5, 0.46),
    xytext=(0.5, 0.58),
    arrowprops=dict(
        arrowstyle="->",
        linewidth=2
    )
)

ax.text(
    0.53,
    0.52,
    "FK: demographic_id",
    fontsize=12,
    va="center"
)


# -----------------------------
# Title
# -----------------------------

ax.text(
    0.5,
    0.88,
    "Database Relationship",
    ha="center",
    va="center",
    fontsize=22,
    fontweight="bold"
)

ax.text(
    0.5,
    0.845,
    "SSB survey data",
    ha="center",
    va="center",
    fontsize=12
)


# -----------------------------
# Formatting
# -----------------------------

ax.set_xlim(0, 1)
ax.set_ylim(0, 0.95)
ax.axis("off")

plt.tight_layout()

plt.savefig(
    "database_relationship.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()