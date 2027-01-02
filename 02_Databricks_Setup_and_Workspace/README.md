# Module 2: Databricks Setup and Workspace

Set up a workspace, navigate it and choose suitable compute.

| Lesson | Folder |
|---|---|
| 2.1 Workspace creation and configuration | `2.1_Workspace_creation_and_configuration` |
| 2.2 UI navigation | `2.2_UI_navigation` |
| 2.4 Notebooks and first pipeline | `2.4_Notebooks_and_first_pipeline` |

## 2.1 Run order
| No. | Notebook | What it does |
|---|---|---|
| 01 | `01_check_workspace` | shows where you are and whether you are an admin |
| 02 | `02_create_shop_objects` | creates `shop_dev.sales` with orders, clicks and logs |
| 03 | `03_create_identities` | creates the group `data_engineers` and the service principal `orders-pipeline` |
| 04 | `04_grant_access` | lets the group read the sales tables |
| 05 | `05_practice_exercises` | exercises with a solution |
| 99 | `99_cleanup` | removes the example data |

## 2.2 Run order
Run `02_create_shop_objects` from lesson 2.1 first.

| No. | File | What it does |
|---|---|---|
| 01 | `01_check_shop_tables` | counts the rows of orders, clicks and logs. First task of the job |
| 02 | `02_build_daily_sales` | builds `shop_dev.sales.daily_sales`, one row per day. Second task of the job |
| 03 | `03_top_products_query` | a query to paste into the SQL Editor |
| 04 | `04_practice_exercises` | find your way around: search, Catalog, SQL Editor, Query History, Jobs & Pipelines |
| 99 | `99_cleanup` | removes the `daily_sales` table |

The job in the video is called `shop_dev_daily_sales`. It runs 01, then 02.

## 2.4 Run order
Run `02_create_shop_objects` from lesson 2.1 first.

| No. | File | What it does |
|---|---|---|
| 01 | `01_notebook_basics` | two languages in one notebook, and a widget |
| 02 | `02_create_landing_volume` | creates the volume `shop_dev.sales.landing` |
| | `data/orders_2027-01-06.csv` | upload this file into the volume |
| 03 | `03_first_pipeline` | loads the file, cleans it, saves `orders_clean` and a view |
| 04 | `04_practice_exercises` | five exercises with answers. Uses `data/orders_2027-01-07.csv` |
| 99 | `99_cleanup` | removes the lab objects |

You need the Databricks Free Edition, or any workspace with Unity Catalog where you are a workspace admin.
