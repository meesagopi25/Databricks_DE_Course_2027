# Data Engineering with Databricks: course syllabus

**Audience:** learners with basic SQL, Python and cloud knowledge. **Aligned to:** Databricks Certified Data Engineer Associate exam guide, August 2026.

## Table of Contents

| S.No. | Module Name | Topics | Objective |
|---|---|---|---|
| **1** | **Foundations** |  | Explain data engineering, Spark and the lakehouse, and why Databricks is used |
| 1.1 |  | **Data engineering fundamentals** |  |
|  |  | Role of a data engineer and the data lifecycle |  |
|  |  | OLTP and OLAP |  |
|  |  | ETL and ELT |  |
|  |  | Batch, incremental and streaming processing |  |
|  |  | Data warehouse, data lake and data lakehouse |  |
| 1.2 |  | **Apache Spark and its architecture** |  |
|  |  | Driver, executors, cluster manager |  |
|  |  | Jobs, stages, tasks and shuffle |  |
|  |  | DataFrames, lazy evaluation, transformations and actions |  |
|  |  | PySpark and Spark SQL |  |
| 1.3 |  | **Introduction to Databricks: what and why?** |  |
|  |  | Platform architecture: control plane and compute plane |  |
|  |  | Core components: Delta Lake and Unity Catalog |  |
|  |  | Where Databricks fits in an enterprise data platform |  |
| **2** | **Databricks Setup and Workspace** |  | Set up a workspace, navigate it and choose suitable compute |
| 2.1 |  | **Workspace creation and configuration** |  |
|  |  | Accounts, workspaces and cloud providers |  |
|  |  | Users, groups and service principals |  |
| 2.2 |  | **UI navigation** |  |
|  |  | Workspace, Catalog Explorer, SQL editor, Jobs and Pipelines |  |
| 2.3 |  | **Compute** |  |
|  |  | All-purpose, job, serverless and SQL warehouse compute |  |
|  |  | Characteristics, limitations and cost models |  |
|  |  | Choosing compute for a workload |  |
| 2.4 |  | **Notebooks and first pipeline** |  |
|  |  | Languages, magic commands and widgets |  |
|  |  | Object hierarchy: catalog, schema, table, view, volume |  |
|  |  | Lab: load a file, transform it, save a table |  |
| **3** | **Data Transformation with Spark SQL and PySpark** |  | Clean, combine and summarise data using SQL and PySpark |
| 3.1 |  | **Reading and writing data** |  |
|  |  | CSV, JSON and Parquet |  |
|  |  | Schema inference and explicit schemas |  |
| 3.2 |  | **Columns, rows and structures** |  |
|  |  | Select, filter, add, drop, split and rename |  |
|  |  | Null handling and data type standardisation |  |
|  |  | Nested data: structs, arrays and explode |  |
| 3.3 |  | **Combining data** |  |
|  |  | Inner, left and cross joins; joins on multiple keys |  |
|  |  | Broadcast joins |  |
|  |  | Union and union all |  |
| 3.4 |  | **Aggregation and deduplication** |  |
|  |  | Count, approximate count distinct, mean and summary |  |
|  |  | Window functions |  |
|  |  | Removing duplicates |  |
| 3.5 |  | **Functions** |  |
|  |  | Built-in functions, user-defined functions and their cost |  |
|  |  | Lab: clean and join retail order data |  |
| **4** | **Delta Lake** |  | Build reliable tables and manage their changes, history and layout |
| 4.1 |  | **Delta Lake fundamentals** |  |
|  |  | Transaction log and ACID guarantees |  |
|  |  | Creating, altering and dropping tables |  |
| 4.2 |  | **Data manipulation** |  |
|  |  | Insert, update, delete and MERGE |  |
| 4.3 |  | **Table history and schema** |  |
|  |  | Time travel and restore |  |
|  |  | Schema enforcement and schema evolution |  |
| 4.4 |  | **Layout and maintenance** |  |
|  |  | Small-file problem, OPTIMIZE and VACUUM |  |
|  |  | Partitioning compared with liquid clustering |  |
|  |  | Predictive optimization |  |
|  |  | Lab: upsert daily changes and recover from a bad load |  |
| **5** | **Data Ingestion and Loading** |  | Choose and build a suitable ingestion method for a given source |
| 5.1 |  | **Ingestion patterns** |  |
|  |  | Batch, streaming and incremental loading |  |
|  |  | Uploading local files |  |
| 5.2 |  | **Incremental file loading** |  |
|  |  | COPY INTO from cloud object storage |  |
|  |  | Auto Loader: directory listing and file notification |  |
|  |  | Auto Loader schema enforcement and evolution |  |
| 5.3 |  | **Structured Streaming essentials** |  |
|  |  | Triggers, output modes and checkpoints |  |
|  |  | Restart and recovery |  |
| 5.4 |  | **Lakeflow Connect** |  |
|  |  | Standard and managed connectors |  |
|  |  | Configuring ingestion from enterprise sources |  |
|  |  | Partner connectors |  |
| 5.5 |  | **Databases, APIs and complex data** |  |
|  |  | JDBC, ODBC and REST ingestion; handling secrets |  |
|  |  | Semi-structured and unstructured data |  |
| 5.6 |  | **Choosing an ingestion method** |  |
|  |  | Volume, frequency, data type and governance needs |  |
|  |  | Lab: ingest arriving JSON files with Auto Loader |  |
| **6** | **Medallion Architecture and Data Modeling** |  | Design bronze, silver and gold layers that serve business needs |
| 6.1 |  | **Medallion architecture** |  |
|  |  | Bronze: raw data and load metadata |  |
|  |  | Silver: cleaned and conformed data |  |
|  |  | Gold: business-ready data |  |
| 6.2 |  | **Data modeling** |  |
|  |  | Facts, dimensions and star schema |  |
|  |  | Slowly changing dimensions, types 1 and 2 |  |
| 6.3 |  | **Gold layer objects** |  |
|  |  | Tables, views, materialized views and streaming tables |  |
|  |  | Serving BI and analytics teams |  |
| 6.4 |  | **Data quality** |  |
|  |  | Validation rules, constraints and quarantine of bad records |  |
|  |  | Lab: model sales data from bronze to gold |  |
| **7** | **Lakeflow Declarative Pipelines** |  | Build and run declarative pipelines with built-in quality checks |
| 7.1 |  | **Declarative pipeline concepts** |  |
|  |  | Imperative compared with declarative |  |
|  |  | Streaming tables and materialized views |  |
| 7.2 |  | **Building pipelines** |  |
|  |  | Pipeline definitions in SQL and Python |  |
|  |  | Development and production modes, full and incremental refresh |  |
| 7.3 |  | **Quality and change data** |  |
|  |  | Expectations: warn, drop and fail |  |
|  |  | Change data capture |  |
|  |  | Lab: rebuild the medallion flow as a pipeline |  |
| **8** | **Orchestration with Lakeflow Jobs** |  | Orchestrate, schedule and control multi-task workflows |
| 8.1 |  | **Jobs and tasks** |  |
|  |  | Notebook, SQL query, dashboard and pipeline tasks |  |
|  |  | Dependencies and the task graph |  |
|  |  | Parameters and values passed between tasks |  |
| 8.2 |  | **Control flow** |  |
|  |  | Retries and timeouts |  |
|  |  | Conditional branching and looping |  |
| 8.3 |  | **Schedules and triggers** |  |
|  |  | Scheduled, file arrival and table update triggers |  |
|  |  | Time-based compared with data-driven triggers |  |
|  |  | Notifications and alerts |  |
|  |  | Lab: orchestrate the pipeline with retries and a trigger |  |
| **9** | **CI/CD and Software Engineering Practices** |  | Version, test and promote code across environments |
| 9.1 |  | **Git folders** |  |
|  |  | Branches, commits, pushes and pull requests |  |
| 9.2 |  | **Testing** |  |
|  |  | Unit testing transformations and validating data |  |
| 9.3 |  | **Declarative Automation Bundles (formerly Asset Bundles)** |  |
|  |  | Bundle structure and resources |  |
|  |  | Variables, overrides and dev, test and prod targets |  |
| 9.4 |  | **Deployment** |  |
|  |  | Databricks CLI: validate, deploy and run |  |
|  |  | Automated CI/CD workflow and secret handling |  |
|  |  | Lab: promote a job from dev to test |  |
| **10** | **Governance and Security with Unity Catalog** |  | Secure and govern data with least-privilege access |
| 10.1 |  | **Unity Catalog model** |  |
|  |  | Metastore, catalogs, schemas and securable objects |  |
|  |  | External locations and storage credentials |  |
| 10.2 |  | **Managed and external tables** |  |
|  |  | Create, modify, delete and convert |  |
| 10.3 |  | **Access control** |  |
|  |  | GRANT, REVOKE and DENY in the UI and SQL |  |
|  |  | Users, groups, service principals and privilege inheritance |  |
| 10.4 |  | **Data protection** |  |
|  |  | Row filters and column masks |  |
|  |  | Attribute-based access control (ABAC) policies |  |
| 10.5 |  | **Lineage, audit and sharing** |  |
|  |  | Lineage and audit logs |  |
|  |  | Delta Sharing overview |  |
|  |  | Lab: restrict customer data by group |  |
| **11** | **Monitoring, Troubleshooting and Optimization** |  | Diagnose failures and improve performance and cost |
| 11.1 |  | **Job and pipeline monitoring** |  |
|  |  | Run history and comparison with baselines |  |
|  |  | Job statuses, upstream blockers, run times and failure rates |  |
| 11.2 |  | **Performance analysis** |  |
|  |  | Spark UI stage metrics |  |
|  |  | Data skew, shuffle and disk spill |  |
|  |  | Adaptive query execution and salting |  |
| 11.3 |  | **Tuning** |  |
|  |  | spark.sql.shuffle.partitions and spark.default.parallelism |  |
|  |  | Executor and driver memory |  |
|  |  | spark.sql.autoBroadcastJoinThreshold |  |
|  |  | Measuring before and after |  |
| 11.4 |  | **Common failures** |  |
|  |  | Cluster startup failures, library conflicts and out-of-memory errors |  |
| 11.5 |  | **Cost management** |  |
|  |  | Main cost drivers, sizing and auto-termination |  |
|  |  | Lab: find and fix a slow, skewed job |  |
| **12** | **Capstone Project** |  | Deliver an end-to-end pipeline as on a real project |
| 12.1 |  | **Requirements and design** |  |
|  |  | Business case, source analysis and architecture decisions |  |
| 12.2 |  | **Build** |  |
|  |  | Ingestion, medallion layers, quality checks and orchestration |  |
| 12.3 |  | **Operate** |  |
|  |  | Permissions, deployment, monitoring and a planted fault to fix |  |
| 12.4 |  | **Review** |  |
|  |  | Present the design and defend the trade-offs |  |
| **13** | **Certification Preparation** |  | Assess readiness and plan the remaining study |
| 13.1 |  | **Exam overview** |  |
|  |  | 45 scored multiple-choice questions, 90 minutes, section weights |  |
| 13.2 |  | **Practice and review** |  |
|  |  | Original scenario-based practice questions |  |
|  |  | Weak-area analysis and study plan |  |

## Exam coverage

| Exam section | Weight | Modules |
|---|---|---|
| Databricks Intelligence Platform | 6% | 1, 2 |
| Data Ingestion and Loading | 21% | 5 |
| Data Transformation and Modeling | 22% | 3, 6, 7 |
| Working with Lakeflow Jobs | 16% | 8 |
| Implementing CI/CD | 10% | 9 |
| Troubleshooting, Monitoring, and Optimization | 10% | 4, 11 |
| Governance and Security | 15% | 10 |

## Suggested delivery: 5 days

| Day | Modules |
|---|---|
| 1 | 1, 2, 3 |
| 2 | 4, 5 |
| 3 | 6, 7, 8 |
| 4 | 9, 10 |
| 5 | 11, 12, 13 |

This is a tight schedule with labs. Allow 7 days if learners are new to Spark.

## Lab environment

Use a company or training Databricks workspace. Free Edition is for non-commercial use and lacks custom compute, so it does not suit corporate training.
