# Module 2: Databricks Setup and Workspace

Set up a workspace, navigate it and choose suitable compute.

| Lesson | Folder |
|---|---|
| 2.1 Workspace creation and configuration | `2.1_Workspace_creation_and_configuration` |

## 2.1 Run order
| No. | Notebook | What it does |
|---|---|---|
| 01 | `01_check_workspace` | shows where you are and whether you are an admin |
| 02 | `02_create_shop_objects` | creates `shop_dev.sales` with orders, clicks and logs |
| 03 | `03_create_identities` | creates the group `data_engineers` and the service principal `orders-pipeline` |
| 04 | `04_grant_access` | lets the group read the sales tables |
| 05 | `05_practice_exercises` | exercises with a solution |
| 99 | `99_cleanup` | removes the example data |

You need the Databricks Free Edition, or any workspace with Unity Catalog where you are a workspace admin.
