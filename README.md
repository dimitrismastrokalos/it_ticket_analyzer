# Mini IT Ticket Analyzer

Αυτό το project δημιουργεί fake IT tickets, κάνει clustering και υπολογίζει priority score. Στη συνέχεια εμφανίζει όλα τα tickets σε ένα interactive Streamlit dashboard.

## Features
- Δημιουργία fake tickets
- Clustering tickets (Login/Hardware/Network)
- Priority scoring (High/Medium/Low)
- Interactive dashboard με filters και charts

## Installation
```bash
git clone <repo_url>
cd it_ticket_analyzer
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py