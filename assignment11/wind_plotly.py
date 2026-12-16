# Assignment 11 optional warm-up - Plotly wind dataset
import plotly.express as px
import plotly.data as pldata

df = pldata.wind(return_type='pandas')

# 1. First and last 10 rows
print(df.head(10))
print(df.tail(10))

# 2. Clean 'strength': values look like "0-1", "4-5" and "6+".
#    Keep the first number of each range and convert it to a float.
df["strength"] = df["strength"].str.replace(r"-.*|\+", "", regex=True).astype(float)
print(df.dtypes)

# 3. Interactive scatter: strength vs frequency, coloured by direction
fig = px.scatter(df, x="strength", y="frequency", color="direction",
                 title="Wind Frequency by Strength and Direction",
                 labels={"strength": "Wind strength (lower bound)", "frequency": "Frequency"})

# 4. Save as wind.html and open it in the browser
fig.write_html("wind.html", auto_open=True)
