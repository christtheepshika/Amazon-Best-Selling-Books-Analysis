
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

print("=" * 60)
print("       AMAZON BEST SELLING BOOKS ANALYSIS")
print("=" * 60)

# Create charts folder
Path("charts").mkdir(exist_ok=True)

# Read dataset
df = pd.read_csv("bestsellers.csv")

# Remove unwanted spaces from column names
df.columns = df.columns.str.strip()

# Check dataset columns
required_columns = [
    "Name", "Author", "User Rating",
    "Reviews", "Price", "Year", "Genre"
]

if not all(column in df.columns for column in required_columns):
    raise ValueError("Dataset is missing required columns.")

# Display dataset information
print("\n1. DATASET INFORMATION")
print("Total Records:", df.shape[0])
print("Total Columns:", df.shape[1])
print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

# Clean data
df = df.dropna(subset=required_columns)

# Create unique book records for book-level analysis
books = df.drop_duplicates(subset=["Name", "Author"]).copy()

# Top 10 most-reviewed books
print("\n2. TOP 10 MOST-REVIEWED BOOKS")

top_books = (
    df.groupby(["Name", "Author"], as_index=False)
    .agg(Reviews=("Reviews", "max"))
    .sort_values(by="Reviews", ascending=False)
    .head(10)
)

print(top_books.to_string(index=False))

# Top 10 popular authors
print("\n3. TOP 10 POPULAR AUTHORS")

popular_authors = (
    books["Author"].value_counts().head(10)
)

print(popular_authors)

# Average rating and price
print("\n4. AVERAGE BOOK DETAILS")

print("Average Rating:", round(df["User Rating"].mean(), 2))
print("Average Price: $", round(df["Price"].mean(), 2))

# Genre analysis
print("\n5. FICTION AND NON-FICTION ANALYSIS")

genre_count = df["Genre"].value_counts()

print(genre_count)

print("\nGenre Percentage:")
print((genre_count / len(df) * 100).round(2))

# Highest-rated books
print("\n6. TOP 10 HIGHEST-RATED BOOKS")

highest_rated = (
    df.sort_values(
        by=["User Rating", "Reviews"],
        ascending=[False, False]
    )
    .drop_duplicates(subset=["Name", "Author"])
    .head(10)
)

print(
    highest_rated[
        ["Name", "Author", "User Rating"]
    ].to_string(index=False)
)

# Yearly bestseller analysis
print("\n7. YEARLY BESTSELLER ANALYSIS")

yearly_books = df["Year"].value_counts().sort_index()

print(yearly_books)

# Visualization settings
sns.set_theme(style="whitegrid")

# Graph 1: Genre analysis
plt.figure(figsize=(8, 5))
sns.barplot(
    x=genre_count.index,
    y=genre_count.values
)
plt.title("Fiction vs Non-Fiction Books")
plt.xlabel("Book Genre")
plt.ylabel("Number of Books")

for i, value in enumerate(genre_count.values):
    plt.text(i, value + 3, str(value), ha="center")

plt.tight_layout()
plt.savefig("charts/genre_analysis.png")
plt.show()

# Graph 2: Popular authors
plt.figure(figsize=(10, 6))
popular_authors.plot(kind="bar")
plt.title("Top 10 Popular Authors")
plt.xlabel("Authors")
plt.ylabel("Number of Unique Books")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/popular_authors.png")
plt.show()

# Graph 3: Top reviewed books
plt.figure(figsize=(10, 6))
sns.barplot(
    data=top_books,
    x="Reviews",
    y="Name"
)
plt.title("Top 10 Most-Reviewed Books")
plt.xlabel("Number of Reviews")
plt.ylabel("Book Name")
plt.tight_layout()
plt.savefig("charts/top_books.png")
plt.show()

# Graph 4: Rating distribution
plt.figure(figsize=(8, 5))
sns.histplot(
    data=df,
    x="User Rating",
    bins=10,
    kde=True
)
plt.title("Distribution of Book Ratings")
plt.xlabel("User Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("charts/rating_distribution.png")
plt.show()

# Graph 5: Price distribution
plt.figure(figsize=(8, 5))
sns.histplot(
    data=df,
    x="Price",
    bins=15,
    kde=True
)
plt.title("Distribution of Book Prices")
plt.xlabel("Book Price ($)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("charts/price_distribution.png")
plt.show()

# Graph 6: Yearly bestseller trend
plt.figure(figsize=(10, 5))
yearly_books.plot(kind="line", marker="o")
plt.title("Amazon Bestselling Books by Year")
plt.xlabel("Year")
plt.ylabel("Number of Bestseller Entries")
plt.xticks(yearly_books.index)
plt.tight_layout()
plt.savefig("charts/yearly_trend.png")
plt.show()

print("\n" + "=" * 60)
print("       PROJECT ANALYSIS COMPLETED SUCCESSFULLY!")
print("       All graphs saved in the charts folder.")
print("=" * 60)

