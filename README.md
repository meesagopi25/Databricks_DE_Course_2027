# Data Engineering with Databricks: course code

Practice code for the video course. There is one folder for each module and one subfolder for each lesson that has code.

## Start here
1. Sign in to a Databricks workspace. The Free Edition is enough for the code so far.
2. In the sidebar, click **Workspace**, then **Create > Git folder**.
3. Paste `https://github.com/meesagopi25/Databricks_DE_Course_2027.git`, choose **GitHub**, and click **Create Git folder**.
4. Open a module, read its README, and run the notebooks in number order.

If Databricks asks for Git credentials, or you don't use Git, download the code from GitHub with **Code > Download ZIP**, unzip it and import the notebooks you need.

## Modules
| No. | Module | Objective | Code |
|---|---|---|---|
| 1 | [Foundations](01_Foundations/) | Explain data engineering, Spark and the lakehouse, and why Databricks is used | 1.3 ready |
| 2 | [Databricks Setup and Workspace](02_Databricks_Setup_and_Workspace/) | Set up a workspace, navigate it and choose suitable compute | 2.1, 2.2 ready |
| 3 | [Data Transformation with Spark SQL and PySpark](03_Data_Transformation_with_Spark_SQL_and_PySpark/) | Clean, combine and summarise data using SQL and PySpark | Planned |
| 4 | [Delta Lake](04_Delta_Lake/) | Build reliable tables and manage their changes, history and layout | Planned |
| 5 | [Data Ingestion and Loading](05_Data_Ingestion_and_Loading/) | Choose and build a suitable ingestion method for a given source | Planned |
| 6 | [Medallion Architecture and Data Modeling](06_Medallion_Architecture_and_Data_Modeling/) | Design bronze, silver and gold layers that serve business needs | Planned |
| 7 | [Lakeflow Declarative Pipelines](07_Lakeflow_Declarative_Pipelines/) | Build and run declarative pipelines with built-in quality checks | Planned |
| 8 | [Orchestration with Lakeflow Jobs](08_Orchestration_with_Lakeflow_Jobs/) | Orchestrate, schedule and control multi-task workflows | Planned |
| 9 | [CI/CD and Software Engineering Practices](09_CICD_and_Software_Engineering_Practices/) | Version, test and promote code across environments | Planned |
| 10 | [Governance and Security with Unity Catalog](10_Governance_and_Security_with_Unity_Catalog/) | Secure and govern data with least-privilege access | Planned |
| 11 | [Monitoring, Troubleshooting and Optimization](11_Monitoring_Troubleshooting_and_Optimization/) | Diagnose failures and improve performance and cost | Planned |
| 12 | [Capstone Project](12_Capstone_Project/) | Deliver an end-to-end pipeline as on a real project | Planned |
| 13 | [Certification Preparation](13_Certification_Preparation/) | Assess readiness and plan the remaining study | Planned |

## Naming standards
| Item | Pattern | Example |
|---|---|---|
| Module folder | `NN_Module_Name` | `02_Databricks_Setup_and_Workspace` |
| Lesson folder | `M.L_Lesson_name` | `2.1_Workspace_creation_and_configuration` |
| Notebook | `NN_what_it_does`, in run order | `02_create_shop_objects.sql` |
| Exercises | the last number before the cleanup, with a solution | `05_practice_exercises.sql` |
| Cleanup | always `99` | `99_cleanup.sql` |
| Catalog | company and environment | `shop_dev` |
| Schema | business area | `sales` |
| Table | plural, lower case | `orders` |

## Good to know
- The examples follow Maya, a junior data engineer at an online shop. All data is made up.
- Some notebooks create objects in your workspace. Use a practice workspace, not a production one.
- `99_cleanup` deletes the example data. Later lessons may use it, so run it only to start again.
- Never put a password or token in a notebook.

## Course documents
- [Course syllabus](Course_Syllabus_Data_Engineering_with_Databricks.md)
- [Coverage map and learning objectives](Coverage_Map_and_Learning_Objectives.md)
- [Project plan](Project_Plan_Databricks_Video_Series.md)
