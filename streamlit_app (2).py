
import streamlit as st
import pandas as pd
import json
from bs4 import BeautifulSoup

st.set_page_config(page_title="Agentic Web Information Extraction", layout="wide")

# ----------------------------
# Sample Data
# ----------------------------
sample_pages = [
    {
        "url": "page_1",
        "html": "<html><body><h1>Wireless Mouse</h1><div class='price'>₹799</div><p>Ergonomic wireless mouse with USB receiver.</p><span class='rating'>4.3</span><div class='category'>Electronics</div></body></html>",
        "ground_truth": {
            "title": "Wireless Mouse",
            "price": "₹799",
            "description": "Ergonomic wireless mouse with USB receiver.",
            "rating": "4.3",
            "category": "Electronics"
        }
    },
    {
        "url": "page_2",
        "html": "<html><body><h1>Running Shoes</h1><span class='price'>₹1999</span><div class='desc'>Lightweight running shoes for daily training.</div><div class='rating'>4.6</div><span class='category'>Footwear</span></body></html>",
        "ground_truth": {
            "title": "Running Shoes",
            "price": "₹1999",
            "description": "Lightweight running shoes for daily training.",
            "rating": "4.6",
            "category": "Footwear"
        }
    }
]

# ----------------------------
# Utility Functions
# ----------------------------
def get_text_safe(tag):
    return tag.get_text(strip=True) if tag else None

def missing_fields(data):
    return [k for k, v in data.items() if v is None]

def parse_html(html):
    return BeautifulSoup(html, "lxml")

def extract_product_data(soup):
    data = {}
    data["title"] = get_text_safe(soup.find("h1"))
    data["price"] = get_text_safe(soup.find(class_="price"))
    data["description"] = get_text_safe(soup.find("p"))
    data["rating"] = get_text_safe(soup.find(class_="rating"))
    data["category"] = get_text_safe(soup.find(class_="category"))
    return data

def agentic_extract(html):
    soup = parse_html(html)
    baseline = extract_product_data(soup)
    route = "baseline_agent"
    return {
        "baseline": baseline,
        "final": baseline,
        "route": route
    }

def compare_prediction(pred, truth):
    rows = []
    for field in truth:
        rows.append({
            "Field": field,
            "Prediction": pred.get(field),
            "Ground Truth": truth.get(field),
            "Match": "✅" if pred.get(field) == truth.get(field) else "❌"
        })
    return pd.DataFrame(rows)

# ----------------------------
# UI
# ----------------------------
st.title("Agentic Web Information Extraction System")

page_names = [p["url"] for p in sample_pages]
selected = st.sidebar.selectbox("Select page", page_names)
page = next(p for p in sample_pages if p["url"] == selected)

output = agentic_extract(page["html"])

st.subheader("Metrics")
col1, col2 = st.columns(2)
col1.metric("Routing", output["route"])
col2.metric("Missing Fields", len(missing_fields(output["baseline"])))

st.subheader("Raw HTML")
st.code(page["html"], language="html")

st.subheader("Output")
st.json(output["final"])

st.subheader("Evaluation")
df = compare_prediction(output["final"], page["ground_truth"])
st.dataframe(df, use_container_width=True)
