import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import re

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("metadata_sample.csv")
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df['abstract_word_count'] = df['abstract'].fillna("").str.split().str.len()
    df_clean = df.dropna(subset=['title', 'publish_time'])
    return df_clean

df = load_data()

st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

year_range = st.slider("Select publication year range",
                       int(df['year'].min()), int(df['year'].max()),
                       (2020, 2021))

filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
st.write(f"Showing {filtered_df.shape[0]} papers from {year_range[0]} to {year_range[1]}")

year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
ax.set_title("Publications by Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

top_journals = filtered_df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
top_journals.plot(kind="barh", ax=ax2)
ax2.set_title("Top 10 Journals")
ax2.set_xlabel("Number of Papers")
ax2.set_ylabel("Journal")
st.pyplot(fig2)

st.subheader("Sample Papers")
st.dataframe(filtered_df[['title','year','journal','abstract']].head(10))


