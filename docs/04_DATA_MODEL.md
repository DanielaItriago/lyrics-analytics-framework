# Data Model

## Overview

This project uses a relational data model designed to support scalable text analytics.

Although the current case study analyzes Taylor Swift's *The Tortured Poets Department*, the same model can be reused for customer reviews, social media posts, surveys or support tickets.

---

## Entity Relationship Model

Artist
│
└── Album
      │
      └── Song
            │
            └── Word Frequency
                     │
                     └── Word

---

## Tables

### Artists

| Field | Description |
|------|-------------|
| artist_id | Unique artist identifier |
| artist_name | Artist name |

---

### Albums

| Field | Description |
|------|-------------|
| album_id | Unique album identifier |
| artist_id | Artist reference |
| album_name | Album name |
| release_year | Release year |

---

### Songs

| Field | Description |
|------|-------------|
| song_id | Unique song identifier |
| album_id | Album reference |
| track_number | Album track number |
| song_name | Song title |
| lyrics | Full lyrics |

---

### Words

| Field | Description |
|------|-------------|
| word_id | Unique word identifier |
| word | Clean word |

---

### Word Frequency

| Field | Description |
|------|-------------|
| song_id | Song reference |
| word_id | Word reference |
| frequency | Number of occurrences |



            RAW DATA
         songs_ttpd.csv
               │
               ▼
      Python Processing
       word_count.py
               │
               ▼
 Analytical Dataset
word_frequency_ttpd.csv
               │
       ┌───────┴────────┐
       ▼                ▼
 Google Sheets      Power BI
 Dashboard          Dashboard


 