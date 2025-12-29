
# Integration Failure Prediction (Supervised ML)

This project predicts whether an integration job will fail using system metrics and integration metadata.

## Model
- Random Forest Classifier

## Features
- Connector type
- Source & destination systems
- Duration, CPU, Memory, Queue length
- Severity

## API
FastAPI endpoint `/predict` returns failure probability.

## How to Run
1. Install dependencies
2. Train model
3. Start API
