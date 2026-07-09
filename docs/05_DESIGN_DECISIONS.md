# Design Decisions

## Why Google Sheets?

The objective was to demonstrate that advanced analytical dashboards can be developed without specialized BI software.

Google Sheets provides:

- Dynamic formulas
- Pivot Tables
- Interactive dashboards
- Data validation
- Automatic calculations

---

## Why normalize the data?

Instead of storing one row per song, the project separates:

- Artist
- Album
- Song
- Word
- Word frequency

This structure improves scalability and makes the framework reusable.

---

## Why two explorers?

The dashboard supports two complementary perspectives.

Lexical Explorer

Starts from a word.

Answers:

Where does this word appear?

Song Explorer

Starts from a song.

Answers:

What vocabulary characterizes this song?

---

## Why automatic narratives?

The dashboard automatically generates textual summaries.

This improves storytelling and simulates executive reporting.

---

## Why a reusable architecture?

Although the case study analyzes Taylor Swift lyrics, the same analytical model can process:

- Customer reviews
- Surveys
- Support tickets
- Product feedback
- Chatbot conversations