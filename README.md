# Frameworks_Assignment

## CORD-19 Data Explorer

This project is a simple data exploration and interactive visualization of the **CORD-19 COVID-19 research dataset**. The goal is to practice basic data analysis, visualization, and building a **Streamlit web application**.

---

## Dataset

* **File used:** `metadata.csv`
* **Source:** [CORD-19 Research Challenge – Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)
* **Contents:**

  * Paper titles and abstracts
  * Publication dates
  * Authors and journals
  * Source information

> Only the `metadata.csv` file was used for this assignment.

---

## Folder Structure

```
Frameworks_Assignment/
├── metadata.csv        # dataset
├── app.py              # Streamlit app
├── analysis.ipynb      # Jupyter notebook for data exploration
├── requirements.txt    # required Python packages
└── README.md           # this file
```

---

## Installation

1. Make sure you have **Python 3.7+** installed.
2. Install required packages:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit app:

```bash
streamlit run app.py
```

---

## Features

* Load and clean the COVID-19 research dataset
* Explore the dataset interactively:

  * Filter by publication year
  * View number of publications per year
  * See top journals publishing COVID-19 research
* Display a sample of research papers

---

## Data Cleaning and Preparation

* Converted `publish_time` to datetime and extracted the year.
* Removed rows missing essential information (`title` or `publish_time`).
* Added `abstract_word_count` column for analysis.

---

## Visualizations

1. **Publications by Year** – Bar chart showing number of papers per year
2. **Top 10 Journals** – Horizontal bar chart of journals publishing most papers
3. **Distribution by Source** – Bar chart of top sources for papers
4. **Word Frequency in Titles** – List of most common words in paper titles

> All visualizations are included in the Streamlit app for interactive exploration.

---

## Key Findings

* Most papers were published in **2020 and 2021** (COVID-19 pandemic peak).
* Top journals include **\[example journals from your analysis]**.
* Common words in titles include: “COVID”, “coronavirus”, “pandemic”, “vaccine”.
* Main sources of papers: **PMC, WHO, etc.**

---

## Reflection

* **Challenges:** Handling missing values, large dataset size, and formatting dates.
* **Learning outcomes:**

  * Basic data cleaning and preparation with pandas
  * Generating plots with matplotlib and seaborn
  * Interactive data exploration with Streamlit

---

