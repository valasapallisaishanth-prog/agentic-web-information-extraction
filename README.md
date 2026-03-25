# Agentic Web Information Extraction System

An applied machine learning system for extracting structured product information from semi-structured HTML pages using an **agentic multi-stage extraction pipeline** with evaluation-driven design.

---

## Overview

This project simulates real-world large-scale catalog understanding systems (similar to those used in e-commerce platforms) by extracting structured attributes from heterogeneous web pages.

The system processes semi-structured HTML, applies rule-based extraction, and dynamically routes difficult cases to fallback modules, improving robustness across diverse page layouts.

---

## Key Features

- **Rule-based DOM extraction** for structured HTML pages  
- **Adaptive fallback routing** for incomplete or noisy layouts  
- **JSON-LD parsing** for structured metadata recovery  
- **Field-level evaluation** across extracted attributes  
- **Streamlit dashboard** for monitoring extraction outputs and routing behavior  
- **Pipeline-based design** for scalable information extraction systems  

---

## Problem Statement

Web pages are inherently **semi-structured**, with inconsistent layouts across sources. Extracting reliable structured data (title, price, category, etc.) requires:

- Handling multiple DOM patterns  
- Recovering missing or noisy fields  
- Adapting extraction strategies dynamically  

This project addresses these challenges using an **agentic extraction approach**.

---

## Pipeline Architecture

Raw HTML
↓
DOM Parsing (BeautifulSoup)
↓
Baseline Extraction (Rule-based)
↓
Missing Field Detection
↓
Fallback Agent
├── Alternate DOM Selectors
└── JSON-LD Extraction
↓
Merged Structured Output
↓
Evaluation (Accuracy, Precision, Recall)


---

## Extracted Fields

- Title  
- Price  
- Description  
- Rating  
- Category  

---

## Evaluation

The system evaluates extraction quality using:

- Field-level accuracy  
- Overall extraction accuracy  
- Precision / Recall / F1-score  

### Example Insight

- Baseline extraction struggles with heterogeneous layouts  
- Agentic fallback improves robustness and reduces missing fields  
- JSON-LD parsing recovers structured metadata when DOM patterns fail  

---

## Streamlit Dashboard

An interactive dashboard is provided for:

- Inspecting raw HTML  
- Viewing baseline vs fallback vs final outputs  
- Monitoring routing decisions  
- Comparing predictions with ground truth  
- Analyzing dataset-level performance  

---

## Project Structure
agentic-web-information-extraction/
│
├── README.md
├── requirements.txt
├── run_pipeline.py
├── streamlit_app.py
│
├── data/
│ ├── sample_pages.json
│ └── hard_pages.json
│
├── results/
│ ├── agentic_results.json
│ ├── comparison_metrics.json
│ ├── field_comparison.csv
│ └── routing_summary.csv
│
└── notebooks/
└── agentic_web_information_extraction_pipeline.ipynb


---

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt

python run_pipeline.py

streamlit run streamlit_app.py

**Skills Demonstrated**
Information Extraction
Semi-Structured Data Processing
HTML / DOM Parsing
Agentic System Design
Evaluation-driven ML Systems
Data Pipeline Design
Streamlit-based Monitoring

**Relevance to Industry
**
This project aligns with real-world problems in:

E-commerce catalog expansion
Web-scale information extraction
Search and recommendation systems
Knowledge base construction

**Recruiter-Facing Summary**

Built an agentic web information extraction pipeline for semi-structured product pages using DOM parsing, adaptive fallback routing, and structured metadata recovery, with evaluation across field-level metrics and a Streamlit dashboard for monitoring system behavior.

**Future Improvements**
Integrate LLM-based extraction for complex layouts
Add confidence scoring for routing decisions
Extend to real-world web crawling pipelines
Support visually rich documents (PDF, OCR)
Scale to large datasets with distributed processing
