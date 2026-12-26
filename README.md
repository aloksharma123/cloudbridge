# CloudBridge

**A simple data integration project that connects APIs with databases.**

CloudBridge demonstrates how data can be collected from external software, processed, and stored in a database for reporting and analytics.

### How it works

```text
External API
     ↓
Authentication
     ↓
Python + Azure Functions
     ↓
Data Validation
     ↓
PostgreSQL Database
```

### Technologies Used
- Python
- REST APIs
- JWT Authentication
- Azure Functions
- PostgreSQL

### Current Features
- API authentication and data retrieval.
- Customer data validation.
- Data storage in PostgreSQL.
- Automated synchronization through Azure Functions.

### Project Status

This is a local proof of concept using a simulated API.

Future development may include real API integration, Azure SQL Database, Azure Key Vault, and Microsoft Power BI.

**Purpose:** To demonstrate the fundamentals of cloud-based data integration and synchronization.
