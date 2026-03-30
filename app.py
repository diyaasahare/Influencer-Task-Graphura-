from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# Load dataset
df = pd.read_excel("post_performance_dataset.xlsx")

# Create engagement score
df["engagement_score"] = (
    df["likes"] * 1 +
    df["comments"] * 2 +
    df["shares"] * 3
)

# Find best posting day per influencer
best_days = (
    df.groupby(["influencer_name", "day_of_week"])["engagement_score"]
    .mean()
    .reset_index()
)

best_day_per_influencer = (
    best_days.sort_values("engagement_score", ascending=False)
    .drop_duplicates("influencer_name")
)

@app.route("/")
def home():

    influencers = df[[
        "influencer_name",
        "phone",
        "email"
    ]].drop_duplicates()

    recommendations = best_day_per_influencer[
        ["influencer_name", "day_of_week"]
    ]

    final_data = influencers.merge(
        recommendations,
        on="influencer_name"
    )

    return render_template(
        "index.html",
        data=final_data.to_dict(orient="records")
    )

if __name__ == "__main__":
    app.run(debug=True)
