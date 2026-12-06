
# VisionBench AI

Synthetic Warehouse Visual Reasoning Benchmark.

## Features

- Synthetic warehouse scene generation
- Structured scene ground truth
- Five question categories:
  - Counting
  - Spatial reasoning
  - Comparison
  - Attribute reasoning
  - Multi-step reasoning
- Dataset validation and export
- Gemini model evaluation
- Failure analysis
- Streamlit dashboard

## Project Structure

- data/: Images, ground truth and datasets
- reports/: Validation and quality reports
- evaluation/: Model evaluation results
- app.py: Interactive dashboard

## Setup

Install dependencies:

    pip install -r requirements.txt

Run dashboard:

    streamlit run app.py

## Important

This is a research prototype. Model scores and benchmark
quality claims require human validation and reproducible
experiments before publication.

