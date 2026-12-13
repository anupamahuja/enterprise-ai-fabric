# Conceptual architecture

## Domain data products
- Manufacturing: equipment telemetry and maintenance events.
- Supply chain: shipment, inventory and supplier events.
- Product quality: inspection outcomes and quality observations.

## Logical layers
1. Sources: synthetic domain events and batch files.
2. Ingestion: scheduled or event-driven pipelines.
3. Storage: S3 landing, standardized and curated zones.
4. Governance: Glue Catalog, contracts, IAM boundaries, encryption, lineage and audit.
5. Consumption: Athena analytics and dashboards.
6. AI/ML: Bedrock knowledge assistant, GraphRAG retrieval and SageMaker experiments.
7. Operations: CI/CD, observability, security posture and FinOps.

## Principles
Keep domain ownership explicit while standardizing interfaces. Treat metadata, lineage and quality as first-class capabilities. Apply least privilege and encryption by default. Prefer serverless/on-demand services in the low-cost portfolio environment.

This is a target-state design; later phases will implement and validate each layer.
