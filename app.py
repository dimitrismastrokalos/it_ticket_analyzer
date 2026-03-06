import streamlit as st
import pandas as pd
from clustering import df  # το df από clustering.py
from priority import calculate_priority
import matplotlib.pyplot as plt

# Υπολογισμός priority για κάθε ticket
df["priority_score"] = df["description"].apply(calculate_priority)

st.title("Mini IT Ticket Analyzer Dashboard")

st.subheader("All Tickets")
st.dataframe(df)

st.subheader("Ticket Count per Cluster")
cluster_counts = df["cluster"].value_counts()
st.bar_chart(cluster_counts)

st.subheader("Top 10 High Priority Tickets")
top_priority = df.sort_values(by="priority_score", ascending=False).head(10)
st.dataframe(top_priority)

# Προαιρετικά: γράφημα priority score
st.subheader("Tickets by Priority Score")
priority_counts = df["priority_score"].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(priority_counts.index, priority_counts.values, color="orange")
ax.set_xlabel("Priority Score")
ax.set_ylabel("Number of Tickets")
st.pyplot(fig)