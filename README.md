# Analyze and Visualize Netflix Stock Data (2017)

## Project Overview

In this project, I act as a **Data Analyst at Yahoo Finance**, supporting the **Netflix Stock Profile** team.  
The goal of this project is to analyze and visualize Netflix’s stock performance in **2017**, helping financial analysts better understand the stock’s behavior, performance, and risk relative to the broader market.

A *stock profile* is a collection of analyses and visualizations that examine different aspects of a publicly traded company.  
This project focuses exclusively on **visual data exploration and comparison** using real financial data.

**Financial Data Source:** Yahoo Finance

---

## Objectives

The project aims to answer the following questions through data visualization:

- How were Netflix stock prices distributed throughout 2017?
- How did Netflix’s **earnings and revenue** perform across the four quarters of 2017?
- How did **actual earnings per share (EPS)** compare to **estimated EPS**?
- How did Netflix’s stock price compare to the **Dow Jones Industrial Average**, a proxy for the broader market?

---

## Visualizations Created

### 1. Distribution of Netflix Stock Prices (2017)
- A statistical visualization (violin plot) showing how Netflix stock prices were distributed throughout the year.
- Helps assess volatility and price concentration.

### 2. Netflix Earnings and Revenue by Quarter
- A grouped bar chart comparing **revenue vs. earnings** across the four quarters of 2017.
- Highlights seasonal trends and quarterly performance differences.

### 3. Actual vs. Estimated Earnings Per Share (EPS)
- A scatter-based comparison of **actual EPS vs. analyst estimates** for each quarter.
- Used to evaluate performance relative to market expectations.

### 4. Netflix Stock Price vs. Dow Jones Industrial Average
- A line plot comparing Netflix’s stock price to the Dow Jones Industrial Average.
- Provides context on Netflix’s performance relative to the broader stock market.

---

## Tools & Libraries Used

- **Python**
- **Pandas** – data loading, cleaning, and preparation
- **NumPy** – numerical operations and indexing
- **Matplotlib** – core plotting and figure management
- **Seaborn** – statistical visualizations (violin plots)

---

## Data Preparation

- Filtered stock data to include **only the year 2017**
- Converted date columns to datetime format
- Created quarterly labels (Q1–Q4)
- Renamed columns (e.g., `Adj Close` → `Price`) for clarity and consistency
- Aggregated daily stock data into quarterly summaries where needed

---

## Project Structure
Analyze-and-Visualize-Netflix-Stock-Data/
│
├── data/
│   ├── netflix_stocks.csv
│   └── dow_jones_stocks.csv
│
├── main.py
├── README.md
└── figures/
├── price_distribution.png
├── earnings_revenue.png
├── eps_comparison.png
└── netflix_vs_dow.png
