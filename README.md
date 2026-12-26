 # CloudBridge – API Integration & Data Synchronization

CloudBridge is a Python-based proof of concept demonstrating how data can be retrieved from external REST APIs, authenticated using JWT, validated, transformed, and stored in a relational database.

The project explores the architecture of a cloud-based data integration platform for centralized reporting and analytics.

## Architecture

**Current demonstration:**

```text
Simulated REST API
       ↓
JWT Authentication
       ↓
Python API Client
       ↓
Azure Functions
       ↓
Data Validation & Transformation
       ↓
PostgreSQL Database
```

**Proposed production architecture:**

```text
Third-Party Software API
       ↓
OAuth 2.0 Authentication
       ↓
Azure Functions
       ↓
Azure Key Vault
       ↓
Azure SQL Database
       ↓
Microsoft Power BI
```

## Technologies

- Python
- REST APIs
- JWT and RSA authentication
- Flask
- Azure Functions
- PostgreSQL
- Requests
- PyJWT

**Planned:** Azure SQL Database, Azure Key Vault, and Power BI integration.

## Implemented Features

- JWT generation and verification.
- Simulated API authentication.
- Bearer-token API requests.
- Customer data retrieval.
- Data validation and transformation.
- PostgreSQL database integration.
- Azure Functions HTTP endpoints.
- Synchronization status reporting.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Health check |
| POST | `/api/sync` | Synchronize customer data |

## Current Status

CloudBridge currently runs locally using a simulated API, Azure Functions, and PostgreSQL.

It is a proof of concept, not a production deployment or live third-party integration.

Azure SQL, Key Vault, Power BI, and real vendor API connectivity are planned for a future implementation.

## Purpose

This project demonstrates the core concepts of API integration, authentication, data synchronization, serverless computing, and database connectivity.

It provides a foundation for designing integrations between enterprise cloud applications and business intelligence platforms.

---

**Language:** Python  
**Project Type:** Cloud Data Integration Proof of Concept