# Netflix Recommendation Engine

A correlation-based recommendation model that predicts which show a Netflix subscriber should watch next. The goal is to keep subscribers engaged and reduce churn.

Built in Excel, with a Python script that reproduces the model and gets the same results.

## Business problem

When a subscriber finishes a show and doesn't find something else to watch, they are more likely to cancel. Netflix needs a reliable way to answer one question: *"Someone liked this show, so what should we put in front of them next?"*

This project answers it with viewing behaviour alone. If the subscribers who spend a lot of time on Show A also spend a lot of time on Show B, then B is a strong next recommendation for anyone watching A.

## Dataset

- 18,000 viewing records
- 2,000 subscribers
- 9 shows: Big Bang Theory, Dahmer, Dark, Dexter, It's Okay To Not Be Okay, Queen Of Tears, Stranger Things, Umbrella Academy, You
- Fields: Subscriber ID, Show Name, Episodes Watched, Avg Episode Length (minutes)

## Method

1. **Feature engineering:** calculated Total Minutes Watched = Episodes Watched × Avg Episode Length. This puts shows with short and long episodes on the same scale. For example, a 23-minute sitcom and a 66-minute drama are compared fairly.
2. **Reshaping:** built a pivot table with one row per subscriber and one column per show, holding total minutes watched.
3. **Descriptive analysis:** compared the average minutes watched per show.
4. **Correlation model:** calculated the Pearson correlation (Excel `CORREL`) between every pair of shows, which gives a 9 × 9 correlation matrix.
5. **Recommendation rule:** recommend shows whose correlation with what the subscriber is watching is 0.7 or higher, ranked from strongest to weakest.

## Results

The model finds three clear audience clusters, plus one standalone show.

### Cluster 1: True crime and thrillers

- Dahmer and You: r = 0.95
- Dexter and You: r = 0.92
- Dahmer and Dexter: r = 0.82

### Cluster 2: Sci-fi and supernatural

- Dark and Umbrella Academy: r = 0.96
- Stranger Things and Umbrella Academy: r = 0.85
- Dark and Stranger Things: r = 0.84

### Cluster 3: Korean drama

- It's Okay To Not Be Okay and Queen Of Tears: r = 0.87

### Standalone: Big Bang Theory

- No meaningful correlation with any other show (all r between -0.04 and 0)
- It has the highest average viewing time, but its audience doesn't predict interest in anything else in this catalogue

Correlations between shows in different clusters are all close to zero (between -0.04 and 0.02).

![Heatmap of show-to-show correlations, ordered by cluster. Three dark red blocks appear along the diagonal: Dahmer, Dexter and You (0.82 to 0.95); Dark, Stranger Things and Umbrella Academy (0.84 to 0.96); and the two Korean dramas (0.87). All other cells, including every Big Bang Theory pair, are near zero.](images/correlation_heatmap.png)

### Average viewing time per subscriber

- Big Bang Theory: 3,025 minutes
- Dahmer: 3,016 minutes
- You: 3,016 minutes
- Dexter: 3,000 minutes
- Stranger Things: 2,037 minutes
- Dark: 2,037 minutes
- Umbrella Academy: 2,035 minutes
- It's Okay To Not Be Okay: 1,549 minutes
- Queen Of Tears: 1,539 minutes

![Horizontal bar chart of average total minutes watched per subscriber. The true crime shows and Big Bang Theory lead at about 3,000 minutes, the sci-fi shows sit at about 2,000, and the two Korean dramas are lowest at about 1,550.](images/average_minutes_by_show.png)

## Recommendations

- **Watching Dahmer:** recommend You, then Dexter
- **Watching Dexter:** recommend You, then Dahmer
- **Watching You:** recommend Dahmer, then Dexter
- **Watching Dark:** recommend Umbrella Academy, then Stranger Things
- **Watching Stranger Things:** recommend Umbrella Academy, then Dark
- **Watching Umbrella Academy:** recommend Dark, then Stranger Things
- **Watching It's Okay To Not Be Okay:** recommend Queen Of Tears
- **Watching Queen Of Tears:** recommend It's Okay To Not Be Okay
- **Watching Big Bang Theory:** no strong match, so fall back to popularity, or to genre for other sitcoms

## Business impact

- **Retention:** subscribers get a strong next pick within their own taste cluster, so there's less time between finishing one show and starting the next.
- **Content strategy:** the clusters show which genres have loyal, binge-watching audiences, which can guide acquisition and commissioning.
- **Marketing:** each cluster can be targeted as its own segment in campaigns and email.
- **Gap to fill:** Big Bang Theory viewers are highly engaged but have no correlated next show. Adding more sitcoms is an opportunity to keep that audience.

## Limitations and next steps

- Correlation shows that viewing goes together, not that one show causes interest in another.
- Nine shows is a small catalogue. At Netflix scale this approach becomes item-based collaborative filtering, using cosine similarity or matrix factorisation.
- The model has no time dimension. It doesn't know the order in which shows were watched.
- Next steps: add ratings and completion rates, test the recommendations with an A/B test on retention, and extend the model to a larger catalogue.

## Repository contents

- `data/Netflix Recommendation Engine.xlsx`: the original Excel model. Sheets are listed in the order they appear:
  - **Raw data:** the source viewing records
  - **Add Calculated Column:** adds the Total Minutes Watched formula
  - **Pivot Table:** one row per subscriber, one column per show
  - **Descriptive Analysis:** average minutes watched by show
  - **Recommendation Model Data:** the pivot data used for the `CORREL` calculations
  - **Correlation Matrix:** the final 9 × 9 model
- `data/raw_viewing_data.csv`: the raw records as a CSV
- `data/subscriber_show_minutes.csv`: the subscriber-by-show pivot
- `data/correlation_matrix.csv`: the correlation matrix
- `data/average_minutes_by_show.csv`: average minutes watched by show
- `src/recommend.py`: Python reproduction of the model
- `images/`: the charts used in this README

## Run the Python version

```bash
pip install pandas
python src/recommend.py                      # full matrix plus recommendations for every show
python src/recommend.py "Stranger Things"    # recommendations for one show
```

## Tools

- Microsoft Excel: calculated columns, pivot tables, `CORREL`, correlation matrix
- Python with pandas: reproduction and verification of the model
- matplotlib: charts
