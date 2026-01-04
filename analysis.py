import pandas as pd
import matplotlib.pyplot as plt


# Quick analysis of the Netflix dataset
df = pd.read_csv("data/netflix_titles.csv")
print("Shape of the dataset:", df.shape)
print("Columns in the dataset:", df.columns.tolist())
print("First 5 rows of the dataset:")
print(df.head())

# Check for missing values
print("Top 10 columns with missing values:")
# Display top 10 columns with missing values
print(df.isnull().sum().sort_values(ascending=False).head(10))

# Distribution of content types (Movie/TV Show)
type_counts = df['type'].value_counts()
print("Counts of each type (Movie/TV Show):")
print(type_counts)


# Plotting the distribution of content ratings
type_counts.plot(kind="bar")
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("movies_vs_tvshows.png", dpi=200)
plt.show()

countries = df["country"].dropna().str.split(
    ",").str[0].str.strip()  # Take the first country listed
top_countries = countries.value_counts().head(10)  # Top 10 countries

print("\nTop 10 countries (first listed country):")
print(top_countries)

top_countries.plot(kind="bar")
plt.title("Top 10 Countries with Most Titles on Netflix")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_countries.png", dpi=200)
plt.show()

# Analyzing release years
years_counts = df["release_year"].value_counts().sort_index()
print("\nReleases per year:")
print(years_counts.tail(10))  # Display last 10 years


# Plotting releases over the years
years_counts.plot(kind="line")
plt.title("Number of Releases Over Time")
plt.xlabel("Release Year")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("releases_over_time.png", dpi=200)
plt.show()

print("\n---CONCLUSIONS---")
print(f"Movies: {type_counts.get('Movie', 0)}")
print(f"TV Shows: {type_counts.get('TV Show', 0)}")
print("Dataset has many missing values in director, country and cast")
print("Strong growth of releases after 2015 (based on release_year)")
