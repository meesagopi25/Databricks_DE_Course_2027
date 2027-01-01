# Databricks notebook source
# MAGIC %md
# MAGIC # 2.1 | 03 Create a group and a service principal
# MAGIC **Goal:** create the same identities as in the video demo, but with code.
# MAGIC **You need:** workspace admin rights. The notebook is safe to run again.
# MAGIC
# MAGIC | Identity | Name | Used for |
# MAGIC |---|---|---|
# MAGIC | Group | `data_engineers` | people who build the pipelines |
# MAGIC | Service principal | `orders-pipeline` | jobs that run without a person |

# COMMAND ----------

from databricks.sdk import WorkspaceClient

GROUP_NAME = "data_engineers"
SP_NAME = "orders-pipeline"

w = WorkspaceClient()  # signs in as you, no password or token in the code

# COMMAND ----------

# Group: create it only if it is missing
# It must be an account group: Unity Catalog cannot grant access to a workspace-only group
GROUPS_API = "/api/2.0/account/scim/v2/Groups"
found = w.api_client.do("GET", GROUPS_API, query={"filter": f'displayName eq "{GROUP_NAME}"'})
if found.get("Resources"):
    group_id = found["Resources"][0]["id"]
    print("Group already exists:", GROUP_NAME)
else:
    group_id = w.api_client.do("POST", GROUPS_API, body={"displayName": GROUP_NAME})["id"]
    print("Created group:", GROUP_NAME)

# Let the group use this workspace
w.api_client.do(
    "PUT",
    f"/api/2.0/preview/permissionassignments/principals/{group_id}",
    body={"permissions": ["USER"]},
)

# COMMAND ----------

# Service principal: create it only if it is missing
sp = next(iter(w.service_principals.list(filter=f'displayName eq "{SP_NAME}"')), None)
if sp is None:
    sp = w.service_principals.create(display_name=SP_NAME, active=True)
    print("Created service principal:", SP_NAME)
else:
    print("Service principal already exists:", SP_NAME)

# COMMAND ----------

# Put the service principal into the group, so it gets the same access as the team
group = w.api_client.do("GET", f"{GROUPS_API}/{group_id}")
members = {m["value"] for m in group.get("members", [])}
if sp.id not in members:
    w.api_client.do(
        "PATCH",
        f"{GROUPS_API}/{group_id}",
        body={
            "schemas": ["urn:ietf:params:scim:api:messages:2.0:PatchOp"],
            "Operations": [{"op": "add", "path": "members", "value": [{"value": sp.id}]}],
        },
    )
print(SP_NAME, "is a member of", GROUP_NAME)
