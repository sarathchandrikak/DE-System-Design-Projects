# Micro-batch vs Streaming Pipeline

## Introduction

Modern data platforms process data using different paradigms depending on business requirements, latency expectations, cost considerations, and system complexity. While traditional batch processing remains relevant for periodic reporting, many organizations are moving toward near real-time and real-time systems to provide fresher insights.

This project demonstrates three different processing approaches using the same dataset:

* Batch Processing
* Micro-batch Processing
* Streaming Processing

The objective is to understand the architectural differences, implementation approaches, and trade-offs between these paradigms.

---

# Project Objectives

The primary objectives of this project are:

* Understand how batch processing works.
* Learn the concept of micro-batching.
* Simulate event-driven streaming.
* Compare latency and complexity among processing methods.
* Observe how analytics evolve as data arrives.
* Build foundational knowledge required for architectures such as:

  * Lambda Architecture
  * Kappa Architecture
  * Medallion Architecture
  * Event-Driven Systems

---

# Business Scenario

Assume an e-commerce company receives customer orders continuously throughout the day.

Management would like to monitor:

* Total Revenue
* Total Orders
* Average Order Value
* Top Customers

The same analytics will be implemented using three different processing approaches.

---

# Dataset

The project generates synthetic order data.

Attributes:

| Column      | Description                |
| ----------- | -------------------------- |
| order_id    | Unique order identifier    |
| customer_id | Customer placing the order |
| amount      | Order amount               |
| timestamp   | Order creation timestamp   |

Example:

```python
{
'order_id':1,
'customer_id':1001,
'amount':350,
'timestamp':'2026-06-25 10:00:00'
}
```

---

# Project Structure

```text
microbatch-vs-streaming/

│
├── data/
│   └── orders.csv
│
├── scripts/
│   ├── generator.py
│   ├── batch.py
│   ├── microbatch.py
│   └── streaming.py
│
├── requirements.txt
│
└── README.md
```

---

# Step 1 – Data Generation

File:

```text
generator.py
```

Purpose:

Generate synthetic order records.

Creates:

```text
orders.csv
```

Number of records:

```text
1000
```

Generated fields:

* order_id
* customer_id
* amount
* timestamp

Execution:

```bash
python generator.py
```

---

# Step 2 – Batch Processing

File:

```text
batch.py
```

Batch processing reads the entire dataset at once.

Workflow:

```text
Orders CSV

↓

Read Entire Dataset

↓

Calculate Metrics

↓

Display Results
```

Metrics calculated:

* Revenue
* Total Orders
* Average Order Value
* Top Customers

Execution:

```bash
python batch.py
```

Characteristics:

Advantages

* Simple implementation
* Easy debugging
* Cost effective

Disadvantages

* High latency
* Data freshness issues
* Inefficient for large datasets

Typical Use Cases

* Daily reporting
* Monthly reports
* Finance reconciliation

---

# Step 3 – Micro-batch Processing

File:

```text
microbatch.py
```

Micro-batching processes small chunks of data periodically.

Workflow:

```text
Orders CSV

↓

50 Records

↓

Metrics

↓

Wait

↓

Next 50 Records

↓

Metrics
```

Chunk size:

```python
50
```

Wait time:

```python
2 seconds
```

Execution:

```bash
python microbatch.py
```

Characteristics

Advantages

* Lower latency
* Fault tolerant
* Better scalability

Disadvantages

* Slightly higher complexity
* Requires state management

Typical Use Cases

* Spark Structured Streaming
* IoT analytics
* Monitoring systems
* Near real-time dashboards

---

# Step 4 – Streaming Processing

File:

```text
streaming.py
```

Streaming processes individual events as soon as they arrive.

Workflow

```text
Order Event

↓

Metrics Update

↓

Dashboard Refresh
```

Simulation

Each record is processed independently.

Delay:

```python
time.sleep(1)
```

Execution:

```bash
python streaming.py
```

Metrics calculated:

* Revenue
* Order Count
* Average Order Value
* Top Customer

Characteristics

Advantages

* Very low latency
* Real-time insights
* Immediate reaction to events

Disadvantages

* Operational complexity
* Stateful processing challenges
* Monitoring overhead

Typical Use Cases

* Fraud Detection
* Payment Systems
* Ride Tracking
* Stock Exchanges

---

# Architecture Comparison

| Feature         | Batch  | Micro-batch | Streaming    |
| --------------- | ------ | ----------- | ------------ |
| Latency         | Hours  | Seconds     | Milliseconds |
| Scalability     | Medium | High        | High         |
| Complexity      | Low    | Medium      | High         |
| Fault Tolerance | High   | High        | Medium       |
| Cost            | Low    | Medium      | High         |
| Freshness       | Low    | Medium      | High         |

---

# Key Learnings

This project demonstrates the fundamental differences between three processing paradigms.

It provides a conceptual foundation for understanding advanced architectures including:

* Lambda Architecture
* Kappa Architecture
* CDC Patterns
* Event Sourcing
* Medallion Architecture
* Data Mesh
* Data Fabric

Understanding these paradigms is essential for designing scalable and efficient modern data platforms.

# Tools used in Processing 

| Model            | Processing Unit                      | Examples                      |
| ---------------- | ------------------------------------ | ----------------------------- |
| Batch            | Large dataset                        | Airflow, Spark Batch          |
| Micro-batch      | Small groups of records              | Spark Structured Streaming    |
| True Streaming   | Event-by-event or very small buffers | Flink, Kafka Streams          |
| Hybrid Streaming | Small internal buffers               | Most modern stream processors |
