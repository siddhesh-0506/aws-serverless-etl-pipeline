# Serverless ETL Pipeline using AWS S3 and Lambda

## Overview
Built an event-driven ETL pipeline using AWS serverless services.

## Workflow
Upload CSV → S3 (Raw Bucket) → Lambda Trigger → Data Processing → Store in Processed Bucket

## Features
- Automatic Lambda trigger on file upload  
- CSV data transformation using Python  
- Separation of raw and processed data  
- Fully serverless architecture  

## Tech Stack
AWS (S3, Lambda), Python, Terraform

## How to Run
1. Deploy infrastructure using Terraform  
2. Upload CSV file to raw bucket  
3. Check processed bucket for output  

## Outcome
Automated data processing pipeline with scalable serverless design.
