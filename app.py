
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Amazon Books Analytics",
    page_icon="📚",
    layout="wide"
)

# Custom CSS

# Custom CSS
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F5F7FB;
    color: #202B3C;
}

/* Main headings */
h1, h2, h3, h4 {
    color: #17365D !important;
}

/* Normal text */
p, label, span, div {
    color: #263445;
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #E8EEF7;
}

/* Sidebar headings and text */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #17365D !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #DCE3ED;
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #34445A !important;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #17365D !important;
}

/* Dataframe text */
[data-testid="stDataFrame"] {
    color: #202B3C;
}

</style>
""", unsafe_allow_html=True)

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("bestsellers.csv")

df = load_data()

# Title
st.title("📚 Amazon Best-Selling Books Analysis")
st.write("Explore Amazon's Top 50 Bestselling Books (2009–2019).")

# Sidebar navigation
st.sidebar.title("📊 Navigation")

page = st.sidebar.radio(
    "Select a Page",
    [
        "Overview",
        "Genre Analysis",
        "Popular Authors",
        "Top Books",
        "Ratings & Prices",
        "Yearly Trends",
        "Data Explorer"
    ]
)

# Filters
st.sidebar.divider()
st.sidebar.subheader("🔍 Filters")

years = sorted(df["Year"].dropna().unique())
genres = sorted(df["Genre"].dropna().unique())

selected_years = st.sidebar.multiselect(
    "Select Year",
    years,
    default=years
)

selected_genres = st.sidebar.multiselect(
    "Select Genre",
    genres,
    default=genres
)

filtered_df = df[
    (df["Year"].isin(selected_years)) &
    (df["Genre"].isin(selected_genres))
]

if filtered_df.empty:
    st.warning("No data found. Please change your filters.")
    st.stop()

st.divider()

# Overview Page
if page == "Overview":

    st.header("📈 Dashboard Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Books", len(filtered_df))
    col2.metric("Total Authors", filtered_df["Author"].nunique())
    col3.metric("Average Rating", round(filtered_df["User Rating"].mean(), 2))
    col4.metric("Average Price", f"${filtered_df['Price'].mean():.2f}")

    st.subheader("📖 Dataset Preview")
    st.dataframe(filtered_df.head(10), width="stretch")

    st.subheader("📚 Genre Distribution")

    genre_count = filtered_df["Genre"].value_counts()

    fig, ax = plt.subplots()
    genre_count.plot(kind="bar", ax=ax)
    ax.set_xlabel("Genre")
    ax.set_ylabel("Number of Books")
    ax.set_title("Books by Genre")
    st.pyplot(fig)
    plt.close(fig)

# Genre Analysis Page
elif page == "Genre Analysis":

    st.header("📊 Genre Analysis")

    genre_count = filtered_df["Genre"].value_counts()

    fig, ax = plt.subplots()
    genre_count.plot(kind="bar", ax=ax)
    ax.set_title("Fiction vs Non-Fiction")
    ax.set_xlabel("Genre")
    ax.set_ylabel("Number of Books")
    st.pyplot(fig)
    plt.close(fig)

    st.write("Genre-wise book count:")
    st.dataframe(
        genre_count.reset_index(),
        width="stretch"
    )

# Popular Authors Page
elif page == "Popular Authors":

    st.header("👨‍💻 Top 10 Popular Authors")

    author_count = filtered_df["Author"].value_counts().head(10)

    fig, ax = plt.subplots()
    author_count.sort_values().plot(kind="barh", ax=ax)
    ax.set_title("Top 10 Authors")
    ax.set_xlabel("Number of Books")
    ax.set_ylabel("Author")
    st.pyplot(fig)
    plt.close(fig)

# Top Books Page
elif page == "Top Books":

    st.header("📚 Top 10 Most-Reviewed Books")

    top_books = (
        filtered_df.groupby(["Name", "Author"])["Reviews"]
        .max()
        .reset_index()
        .sort_values("Reviews", ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(
        top_books["Name"].iloc[::-1],
        top_books["Reviews"].iloc[::-1]
    )
    ax.set_title("Most-Reviewed Books")
    ax.set_xlabel("Number of Reviews")
    ax.set_ylabel("Book Name")
    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(top_books, width="stretch")

# Ratings and Prices Page
elif page == "Ratings & Prices":

    st.header("⭐ Ratings and Price Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Rating Distribution")

        fig, ax = plt.subplots()
        ax.hist(filtered_df["User Rating"].dropna(), bins=10, edgecolor="black")
        ax.set_xlabel("User Rating")
        ax.set_ylabel("Number of Books")
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        st.subheader("Price Distribution")

        fig, ax = plt.subplots()
        ax.hist(filtered_df["Price"].dropna(), bins=15, edgecolor="black")
        ax.set_xlabel("Price")
        ax.set_ylabel("Number of Books")
        st.pyplot(fig)
        plt.close(fig)

# Yearly Trends Page
elif page == "Yearly Trends":

    st.header("📅 Yearly Bestseller Trends")

    year_count = (
        filtered_df.groupby("Year")
        .size()
        .reset_index(name="Number of Books")
    )

    fig, ax = plt.subplots()
    ax.plot(
        year_count["Year"],
        year_count["Number of Books"],
        marker="o"
    )
    ax.set_title("Yearly Bestseller Trend")
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Books")
    ax.grid(True)
    st.pyplot(fig)
    plt.close(fig)

# Data Explorer Page
elif page == "Data Explorer":

    st.header("📋 Explore Book Dataset")

    st.write("View and download the filtered book records.")

    st.dataframe(filtered_df, width="stretch")

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download Dataset",
        data=csv,
        file_name="filtered_books.csv",
        mime="text/csv"
    )

# Footer
st.divider()
st.caption("Amazon Best-Selling Books Analysis | Python Data Analytics Project")
