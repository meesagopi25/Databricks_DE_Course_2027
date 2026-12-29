# Coverage map and learning objectives

**Exam:** Databricks Certified Data Engineer Associate (exam published 4 May 2026, guide updated 6 August 2026).
**Status:** draft for your review. Objective wording in Part 1 is shortened; the codes (1.1, 2.3 and so on) are my own numbering of the guide's bullets.

## Part 1: Coverage map (exam objective to video)

| Code | Exam objective (shortened) | Videos |
|---|---|---|
| **1** | **Databricks Intelligence Platform (6%)** | |
| 1.1 | Core components: architecture, Delta Lake, Unity Catalog | 2, 3, 11, 39 |
| 1.2 | Compute services, limits, cost; choosing compute | 5, 49 |
| **2** | **Data Ingestion and Loading (21%)** | |
| 2.1 | Batch, streaming and incremental patterns | 17, 21, 22, 26 |
| 2.2 | `COPY INTO` | 19 |
| 2.3 | Auto Loader with schema enforcement and evolution | 15, 20 |
| 2.4 | Configure Lakeflow Connect | 22 |
| 2.5 | JDBC/ODBC and REST ingestion | 23 |
| 2.6 | Choose an ingestion method | 18 |
| 2.7 | Semi-structured and unstructured data | 7, 22 |
| **3** | **Data Transformation and Modeling (22%)** | |
| 3.1 | Clean bronze data into silver | 8, 27 |
| 3.2 | Joins and unions | 9 |
| 3.3 | Manipulate columns, rows and structures | 8 |
| 3.4 | Deduplication and aggregation | 10 |
| 3.5 | Basic tuning parameters | 47 |
| 3.6 | Gold objects: tables, views, materialized views, streaming tables | 28, 29 |
| 3.7 | Data quality checks | 24, 30 |
| **4** | **Working with Lakeflow Jobs (16%)** | |
| 4.1 | Control flow: retries, branching, looping | 34 |
| 4.2 | Task types and dependencies | 32, 33 |
| 4.3 | Schedules and trigger types | 35 |
| 4.4 | Time-based or data-driven triggers | 35 |
| **5** | **Implementing CI/CD (10%)** | |
| 5.1 | Git folders, branches, pull requests | 36 |
| 5.2 | Bundle variables and overrides | 37 |
| 5.3 | Deploy with Declarative Automation Bundles | 38 |
| 5.4 | Databricks CLI for bundles | 38 |
| **6** | **Troubleshooting, Monitoring, Optimization (10%)** | |
| 6.1 | Job run history and trends | 45 |
| 6.2 | Pipeline health in the Jobs UI | 45 |
| 6.3 | Skew, shuffle and spill in the Spark UI | 6, 46, 47 |
| 6.4 | Liquid clustering and predictive optimization | 16 |
| 6.5 | Cluster startup, library and memory failures | 48 |
| **7** | **Governance and Security (15%)** | |
| 7.1 | Managed and external tables | 41 |
| 7.2 | `GRANT`, `REVOKE`, `DENY` | 40, 42 |
| 7.3 | Column masking and row-level security | 43 |
| 7.4 | ABAC policies | 44 |

**Result:** all 33 objectives have at least one video. Videos 1, 4, 12, 13, 14, 25, 31, 50, 51 and 52 support the series but map to no single objective.

## Part 2: Learning objective per video

"After this video, students can..."

**Demo:** ✅ expected to work on Free Edition · 🔍 test first · 📊 plan on slides. These are estimates until you test them.

### Module 1: Foundations

| # | Video | After this video, students can... | Exam | Demo |
|---|---|---|---|---|
| 1 | Why data engineering? | explain how raw order data becomes a business answer | Support | 📊 |
| 2 | Why the lakehouse? | compare warehouse, lake and lakehouse, and pick one for a scenario | 1.1 | 📊 |
| 3 | Free Edition setup | set up a workspace and find the catalog, notebooks and compute | 1.1 | ✅ |
| 4 | Your first pipeline | load a file, transform it and save a table | Support | ✅ |
| 5 | Notebooks and compute | choose the right compute for a workload and justify it | 1.2 | 🔍 |

### Module 2: Spark essentials

| # | Video | After this video, students can... | Exam | Demo |
|---|---|---|---|---|
| 6 | How Spark works | describe jobs, stages, tasks and shuffles | 6.3 | 📊 |
| 7 | Reading files and JSON | read CSV and nested JSON with a defined schema | 2.7 | ✅ |
| 8 | Transformations in SQL and PySpark | clean, filter, reshape and explode data in either language | 3.1, 3.3 | ✅ |
| 9 | Joins and unions | choose and write the right join and check the row counts | 3.2 | ✅ |
| 10 | Aggregations, windows, duplicates | summarise orders and remove duplicates correctly | 3.4 | ✅ |

### Module 3: Delta Lake

| # | Video | After this video, students can... | Exam | Demo |
|---|---|---|---|---|
| 11 | Why Delta Lake? | show what goes wrong without transactions | 1.1 | ✅ |
| 12 | Tables and schemas | create a table and explain schema enforcement | Support | ✅ |
| 13 | `MERGE` | insert and update orders without duplicates | Support | ✅ |
| 14 | Time travel | find and restore an earlier table version | Support | ✅ |
| 15 | Schema evolution | handle a new source column safely | 2.3 | ✅ |
| 16 | Clustering and maintenance | explain when to use liquid clustering and predictive optimization | 6.4 | 🔍 |

### Module 4: Ingestion

| # | Video | After this video, students can... | Exam | Demo |
|---|---|---|---|---|
| 17 | Batch, streaming, incremental | pick a loading pattern from a freshness requirement | 2.1 | ✅ |
| 18 | Choosing an ingestion method | justify a method by volume, frequency, data type and governance | 2.6 | 📊 |
| 19 | `COPY INTO` | load new files only, and rerun safely | 2.2 | ✅ |
| 20 | Auto Loader | ingest arriving files with schema handling | 2.3 | ✅ |
| 21 | Checkpoints and recovery | restart a failed stream without losing or repeating data | 2.1 | ✅ |
| 22 | Lakeflow Connect | tell standard and managed connectors apart and configure one | 2.1, 2.4, 2.7 | 🔍 |
| 23 | JDBC and REST ingestion | pull data from an API or database into a governed table | 2.5 | 🔍 |
| 24 | Handling bad data | isolate bad records and report them | 3.7 | ✅ |

### Module 5: Medallion pipelines

| # | Video | After this video, students can... | Exam | Demo |
|---|---|---|---|---|
| 25 | Why medallion? | explain what belongs in bronze, silver and gold | Support | 📊 |
| 26 | Bronze | build an incremental raw layer with load metadata | 2.1 | ✅ |
| 27 | Silver | produce clean, typed, deduplicated tables | 3.1 | ✅ |
| 28 | Gold objects | choose between a table, view, materialized view and streaming table | 3.6 | ✅ |
| 29 | Declarative pipelines | rebuild the flow with Lakeflow pipelines | 3.6 | ✅ |
| 30 | Data quality expectations | set rules that warn, drop or fail | 3.7 | ✅ |
| 31 | Change data capture and history | apply changes and keep customer history | Support | 🔍 |

### Module 6: Jobs and deployment

| # | Video | After this video, students can... | Exam | Demo |
|---|---|---|---|---|
| 32 | Lakeflow Jobs | create a job with notebook, SQL, dashboard and pipeline tasks | 4.2 | ✅ |
| 33 | Dependencies and parameters | build a task graph and pass values between runs | 4.2 | ✅ |
| 34 | Retries, branching, looping | make a job respond to failures and conditions | 4.1 | ✅ |
| 35 | Triggers | choose scheduled, file arrival or table update triggers | 4.3, 4.4 | 🔍 |
| 36 | Git folders | branch, commit, push and open a pull request | 5.1 | 🔍 |
| 37 | Bundle configuration | set different values for dev, test and prod | 5.2 | 🔍 |
| 38 | Deploy with bundles and CLI | validate and deploy a job from the command line | 5.3, 5.4 | 🔍 |

### Module 7: Governance

| # | Video | After this video, students can... | Exam | Demo |
|---|---|---|---|---|
| 39 | Why Unity Catalog? | explain central governance and trace a table's lineage | 1.1 | ✅ |
| 40 | Catalogs, schemas, hierarchy | organise objects and predict inherited access | 7.2 | ✅ |
| 41 | Managed and external tables | choose between them and convert one | 7.1 | 🔍 |
| 42 | Permissions | grant, revoke and deny access at the right level | 7.2 | 🔍 |
| 43 | Column masking and row filters | restrict sensitive data by group | 7.3 | 🔍 |
| 44 | ABAC policies | explain how one tag-based policy protects many tables | 7.4 | 🔍 |

### Module 8: Operations, project and exam

| # | Video | After this video, students can... | Exam | Demo |
|---|---|---|---|---|
| 45 | Monitoring jobs | compare runs with a baseline and find the upstream blocker | 6.1, 6.2 | ✅ |
| 46 | Reading the Spark UI | recognise skew, shuffle and spill from stage metrics | 6.3 | 📊 |
| 47 | Fixing slow queries | apply a fix or tuning setting and measure the result | 3.5, 6.3 | 🔍 |
| 48 | Compute failures | diagnose startup, library and out-of-memory errors | 6.5 | 📊 |
| 49 | Controlling cost | name the main cost drivers and reduce one | 1.2 | 📊 |
| 50 | Capstone: build | run the full pipeline from raw files to gold | Support | ✅ |
| 51 | Capstone: debug | find and fix a planted fault | Support | ✅ |
| 52 | Exam preparation | find weak areas with your own practice questions | All | 📊 |

## Part 3: What to review

- **Series length:** 52 videos. Masking and ABAC are separate (43, 44), as are capstone build and debug (50, 51).
- **Changes from the delegation plan:** deployment bundles are two videos (37, 38).
- **Your judgment:** which topics do your students struggle with most? Give those more time.
- **Test early:** every video marked 🔍.
