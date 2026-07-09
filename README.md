# Lyrics Analytics Framework

### Case Study 01 — Taylor Swift | The Tortured Poets Department (Standard Edition)
![Python](https://img.shields.io/badge/Python-3.12-blue)

![Google Sheets](https://img.shields.io/badge/Google%20Sheets-Dashboard-34A853)

![Text Analytics](https://img.shields.io/badge/Text-Analytics-orange)

![Portfolio](https://img.shields.io/badge/Portfolio-Project-blueviolet)

*A reusable Text Analytics Framework built in Google Sheets to transform unstructured lyrics into structured analytical insights.*

## Live Dashboard

Google Sheets Dashboard

View Interactive Dashboard https://docs.google.com/spreadsheets/d/1V2SlXvEw-RSjIwjXMNCu_TlJx_-wJ6B_oUYSeGvjuhQ/edit?usp=sharing

# 📸 Dashboard Preview

![Complete Dashboard](assets/dashboard_complete.png)

## Album Overview

![Album Overview](assets/dashboard_overview.png)

---

## Lexical Explorer

![Lexical Explorer](assets/lexical_explorer.png)

---

## Song Explorer

![Song Explorer](assets/song_explorer.png)

---

## 📖 Project Overview

This project demonstrates how unstructured text can be transformed into meaningful analytical insights using only Google Sheets.

Using the lyrics from Taylor Swift's *The Tortured Poets Department (Standard Edition)* as a case study, I designed a reusable text analytics framework capable of exploring vocabulary, lexical diversity, word frequency, and song-level language patterns through an interactive dashboard.

Although this implementation focuses on song lyrics, the same framework can be applied to customer reviews, survey responses, chatbot conversations, support tickets, or any other unstructured text dataset.

The objective was not simply to count words, but to build a scalable analytical solution that combines data modeling, dynamic formulas, pivot tables, and dashboard design into a reusable reporting framework.

## 📊 Dataset Overview

The dataset was built from the official lyrics of the 16 tracks included in the Standard Edition of *The Tortured Poets Department*.

After cleaning and tokenizing the lyrics, every word was stored at song level, allowing detailed lexical analysis across the entire album.

### Dataset Summary

| Metric | Value |
|---------|------:|
| Artist | Taylor Swift |
| Album | The Tortured Poets Department (Standard Edition) |
| Songs | 16 |
| Total Words | 2,828 |
| Unique Words | 1,111 |
| Average Words per Song | 176.75 |


## 🗂️ Data Model

The project follows a normalized data model designed to separate metadata, processed text, analytical metrics, and dashboard outputs.

| Table | Purpose |
|-------|---------|
| artists | Artist metadata |
| albums | Album information |
| songs_ttptd | Song catalog |
| words | Tokenized lyrics |
| word_frequency | Word occurrences by song |
| metrics | Global KPIs |
| chart_data | Dynamic tables for the Lexical Explorer |
| song_chart_data | Dynamic tables for the Song Explorer |

This structure makes the framework reusable for any artist, album, or text corpus by replacing the input dataset while preserving the analytical model.


## 📈 Dashboard Features

The dashboard was designed to answer analytical questions at three different levels: album, vocabulary, and song.

### 📊 Album Overview

Provides a high-level summary of the complete dataset.

**KPIs**

- Total Songs
- Total Words
- Unique Words
- Average Words per Song

---

### 📚 Dominant Vocabulary

Displays the 20 most frequently used words across the entire album, helping identify the dominant vocabulary and recurring linguistic patterns.

---

### 🔍 Lexical Explorer

Interactive module for exploring individual words.

Users can:

- Select any word from the album
- See how many songs contain the word
- View total mentions across the album
- Identify the song with the highest usage
- Review the complete ranking by song
- Generate automatic textual insights

---

### 🎵 Song Explorer

Interactive module for exploring each song individually.

Users can:

- Select any song
- Analyze total and unique words
- Measure lexical diversity
- Identify the most repeated word
- Explore the dominant vocabulary
- Generate automatic song summaries


## ⚙️ Technical Highlights

The framework was designed to demonstrate analytical thinking, reusable architecture, and advanced Google Sheets capabilities.

### Data Processing

- Lyrics cleaning and normalization
- Word tokenization
- Dynamic frequency calculations
- Song-level aggregation
- Album-level aggregation

### Analytical Engine

- Dynamic QUERY functions
- Pivot Tables
- Dynamic Arrays
- Data Validation dropdowns
- KPI calculations
- Automatic summary generation

### Dashboard Design

- Interactive navigation
- Dynamic visualizations
- Executive KPI cards
- Storytelling-oriented layout
- Reusable dashboard architecture

### Scalability

The analytical model is independent of the dataset itself.

By replacing the input tables (artists, albums, songs, and words), the same framework can analyze:

- Customer Reviews
- Survey Responses
- Support Tickets
- Product Feedback
- Social Media Posts
- Chatbot Conversations
- Any structured text corpus
---

## 🏗 Project Architecture

```
Raw Lyrics
      │
      ▼
Data Collection
      │
      ▼
Text Cleaning
      │
      ▼
Tokenization
      │
      ▼
Word Frequency Dataset
      │
      ▼
Normalized Data Model
      │
      ├──────────────┐
      ▼              ▼
Google Sheets     Power BI
Interactive BI    Future BI
```

---

## 📂 Project Structure

```text
Text Analytics Framework
│
├── data
├── scripts
├── dashboard_sheets
├── assets
├── docs
├── PROJECT_PLAN.md
├── DATA_MODEL.md
└── README.md
```

---

## 🛠 Technologies

- Programming

• Python

Libraries

• Pandas
• NLTK

Analytics

• Google Sheets
• Pivot Tables
• QUERY
• Dynamic Arrays

Visualization

• Google Sheets Dashboard

Future Stack

• SQL
• Power BI

---

## 📈 Current Progress

| Phase | Status |
|--------|--------|
| Project Planning | ✅ |
| Data Modeling | ✅ |
| Python Processing | ✅ |
| Interactive Google Sheets Dashboard ✅
| SQL Database | ⏳ |
| Power BI Dashboard | ⏳ |

---

## 💼 Business Applications

This framework is designed to be independent of the data source.

The same workflow can analyze:

| Case Study | Business Equivalent |
|------------|---------------------|
| Song Lyrics | Customer Reviews |
| Songs | Products |
| Albums | Categories |
| Words | Keywords |
| Word Frequency | Keyword Frequency |
Customer Reviews
Employee Feedback
Support Tickets
Survey Responses
Social Media Posts
Product Reviews
Chatbot Conversations
Knowledge Bases


---

## 🚀 Future Roadmap

- Sentiment Analysis
- Album Comparison
- Era Comparison
- Bigrams & Trigrams
- Topic Modeling
- SQL Implementation
- Power BI Dashboard

---

## 👩‍💻 About this project

This repository is part of my personal data analytics portfolio.

It reflects how I approach analytical problems: starting with a question, designing a scalable data model, building a reproducible workflow, and transforming raw information into meaningful insights.