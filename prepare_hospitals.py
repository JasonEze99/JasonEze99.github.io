import pandas as pd

hospitals = pd.read_csv("Capstone Data.csv", dtype={"Facility ID": "string"})

states = ["MI", "OH", "IN", "WI"]
regional = hospitals[
    hospitals["Hospital Type"].eq("Acute Care Hospitals")
    & hospitals["State"].isin(states)
]

print("Regional acute care hospitals:", len(regional))
print(regional["State"].value_counts().sort_index())

stars = pd.to_numeric(regional["Hospital overall rating"], errors="coerce")
has_rating = stars.isin([1, 2, 3, 4, 5])

print("Hospitals with a rating:", has_rating.sum())
print("Hospitals without a rating:", (~has_rating).sum())

rating_by_state = (
    regional.assign(has_rating=has_rating)
    .groupby("State")["has_rating"]
    .agg(total="size", rated="sum")
)

rating_by_state["unrated"] = rating_by_state["total"] - rating_by_state["rated"]
rating_by_state["unrated_pct"] = (
    100 * rating_by_state["unrated"] / rating_by_state["total"]
).round(1)

print(rating_by_state)

worse = pd.to_numeric(regional["Count of READM Measures Worse"], errors="coerce")
total = pd.to_numeric(regional["Count of Facility READM Measures"], errors="coerce")

valid_counts = (total > 0) & (worse >= 0) & (worse <= total)
worse_pct = 100 * worse.where(valid_counts) / total.where(valid_counts)

print("Hospitals ready for the star-rating comparison:",
      (has_rating & worse_pct.notna()).sum())

ready = has_rating & worse_pct.notna()

comparison = pd.DataFrame({
    "stars": stars[ready].astype(int),
    "worse_pct": worse_pct[ready],
})

by_stars = comparison.groupby("stars")["worse_pct"].agg(
    hospitals="size",
    average_worse_pct="mean",
)

print("\nReadmission measures by overall star rating")
print(by_stars.round(1))
