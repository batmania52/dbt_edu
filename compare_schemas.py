import json
import yaml

# Hardcoded schema.yml contents
stg_schema_yml_content = """
version: 2

models:
  - name: stg_order
    description: "Staging model for orders data"
    config:
      materialized: incremental
      incremental_strategy: append
      schema: stg
    columns:
      - name: order_id
        description: "Primary key for orders"
        data_type: integer
      - name: customer_id
        description: "Foreign key to customers"
        data_type: integer
      - name: order_date
        description: "Date of the order"
        data_type: timestamp without time zone
      - name: total_amount
        description: "Total amount of the order"
        data_type: numeric(10)
  - name: stg_order_items
    description: "Staging model for order items data"
    config:
      materialized: incremental
      incremental_strategy: append
      schema: stg
    columns:
      - name: order_item_id
        description: "Primary key for order items"
        data_type: integer
      - name: order_id
        description: "Foreign key to orders"
        data_type: integer
      - name: product_id
        description: "Product ID"
        data_type: integer
      - name: quantity
        description: "Quantity of the product"
        data_type: integer
      - name: price
        description: "Price of the product"
        data_type: numeric(10)
  - name: stg_test001
    description: "Staging model for test001 data"
    config:
      materialized: incremental
      incremental_strategy: append
      schema: stg
    columns:
      - name: id
        description: "Primary key for test001"
        data_type: integer
      - name: name
        description: "Name for test001"
        data_type: character varying(100)
      - name: created_at
        description: "Creation timestamp for test001"
        data_type: timestamp without time zone
  - name: stg_test002
    description: "Staging model for test002 data"
    config:
      materialized: incremental
      incremental_strategy: append
      schema: stg
    columns:
      - name: id
        description: "Primary key for test002"
        data_type: integer
      - name: name
        description: "Name for test002"
        data_type: character varying(100)
      - name: reg_dttm
        description: "Registration timestamp for test002"
        data_type: timestamp without time zone
"""

marts_schema_yml_content = """
version: 2

models:
  - name: orders_mart
    description: "Mart model for orders data"
    config:
      materialized: incremental
      incremental_strategy: append
      schema: marts
    columns:
      - name: order_id
        description: "Primary key for orders"
        data_type: integer
      - name: customer_id
        description: "Foreign key to customers"
        data_type: integer
      - name: order_date
        description: "Date of the order"
        data_type: timestamp without time zone
      - name: total_amount
        description: "Total amount of the order"
        data_type: numeric(10)
      - name: product_id
        description: "Product ID"
        data_type: integer
      - name: quantity
        description: "Quantity of the product"
        data_type: integer
      - name: price
        description: "Price of the product"
        data_type: numeric(10)
      - name: item_total
        description: "Total amount for the item"
        data_type: numeric
"""

# Hardcoded database query results
db_query_results = [
  {
    "table_schema": "marts",
    "table_name": "orders_mart",
    "column_name": "order_id",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "marts",
    "table_name": "orders_mart",
    "column_name": "customer_id",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "marts",
    "table_name": "orders_mart",
    "column_name": "order_date",
    "data_type": "timestamp without time zone",
    "character_maximum_length": None,
    "numeric_precision": None,
    "numeric_scale": None
  },
  {
    "table_schema": "marts",
    "table_name": "orders_mart",
    "column_name": "total_amount",
    "data_type": "numeric",
    "character_maximum_length": None,
    "numeric_precision": 10,
    "numeric_scale": 2
  },
  {
    "table_schema": "marts",
    "table_name": "orders_mart",
    "column_name": "product_id",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "marts",
    "table_name": "orders_mart",
    "column_name": "quantity",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "marts",
    "table_name": "orders_mart",
    "column_name": "price",
    "data_type": "numeric",
    "character_maximum_length": None,
    "numeric_precision": 10,
    "numeric_scale": 2
  },
  {
    "table_schema": "marts",
    "table_name": "orders_mart",
    "column_name": "item_total",
    "data_type": "numeric",
    "character_maximum_length": None,
    "numeric_precision": None,
    "numeric_scale": None
  },
  {
    "table_schema": "stg",
    "table_name": "stg_order",
    "column_name": "order_id",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "stg",
    "table_name": "stg_order",
    "column_name": "customer_id",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "stg",
    "table_name": "stg_order",
    "column_name": "order_date",
    "data_type": "timestamp without time zone",
    "character_maximum_length": None,
    "numeric_precision": None,
    "numeric_scale": None
  },
  {
    "table_schema": "stg",
    "table_name": "stg_order",
    "column_name": "total_amount",
    "data_type": "numeric",
    "character_maximum_length": None,
    "numeric_precision": 10,
    "numeric_scale": 2
  },
  {
    "table_schema": "stg",
    "table_name": "stg_order_items",
    "column_name": "order_item_id",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "stg",
    "table_name": "stg_order_items",
    "column_name": "order_id",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "stg",
    "table_name": "stg_order_items",
    "column_name": "product_id",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "stg",
    "table_name": "stg_order_items",
    "column_name": "quantity",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "stg",
    "table_name": "stg_order_items",
    "column_name": "price",
    "data_type": "numeric",
    "character_maximum_length": None,
    "numeric_precision": 10,
    "numeric_scale": 2
  },
  {
    "table_schema": "stg",
    "table_name": "stg_test001",
    "column_name": "id",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "stg",
    "table_name": "stg_test001",
    "column_name": "name",
    "data_type": "character varying",
    "character_maximum_length": 100,
    "numeric_precision": None,
    "numeric_scale": None
  },
  {
    "table_schema": "stg",
    "table_name": "stg_test001",
    "column_name": "created_at",
    "data_type": "timestamp without time zone",
    "character_maximum_length": None,
    "numeric_precision": None,
    "numeric_scale": None
  },
  {
    "table_schema": "stg",
    "table_name": "stg_test002",
    "column_name": "id",
    "data_type": "integer",
    "character_maximum_length": None,
    "numeric_precision": 32,
    "numeric_scale": 0
  },
  {
    "table_schema": "stg",
    "table_name": "stg_test002",
    "column_name": "name",
    "data_type": "character varying",
    "character_maximum_length": 100,
    "numeric_precision": None,
    "numeric_scale": None
  },
  {
    "table_schema": "stg",
    "table_name": "stg_test002",
    "column_name": "reg_dttm",
    "data_type": "timestamp without time zone",
    "character_maximum_length": None,
    "numeric_precision": None,
    "numeric_scale": None
  }
]

def parse_yml_schemas(stg_yml, marts_yml):
    parsed_schemas = {}
    for yml_content in [stg_yml, marts_yml]:
        data = yaml.safe_load(yml_content)
        for model in data.get('models', []):
            model_name = model['name']
            schema_name = model['config']['schema']
            full_table_name = f"{schema_name}.{model_name}"
            parsed_schemas[full_table_name] = {}
            for col in model.get('columns', []):
                col_name = col['name']
                data_type = col['data_type']
                # Handle numeric(precision) in YAML
                if data_type.startswith('numeric(') and ')' in data_type:
                    data_type = 'numeric'
                # Handle character varying(length) in YAML
                if data_type.startswith('character varying(') and ')' in data_type:
                    data_type = 'character varying'
                parsed_schemas[full_table_name][col_name] = data_type
    return parsed_schemas

def parse_db_results(db_results):
    db_schemas = {}
    for row in db_results:
        schema_name = row['table_schema']
        table_name = row['table_name']
        full_table_name = f"{schema_name}.{table_name}"
        if full_table_name not in db_schemas:
            db_schemas[full_table_name] = {}
        col_name = row['column_name']
        data_type = row['data_type']
        db_schemas[full_table_name][col_name] = data_type
    return db_schemas

def compare_schemas(yml_schemas, db_schemas):
    discrepancies = []

    # Check for tables in YML but not in DB
    for yml_table in yml_schemas:
        if yml_table not in db_schemas:
            discrepancies.append(f"Table '{yml_table}' found in YML but not in database.")

    # Check for tables in DB but not in YML (only for stg and marts schemas)
    for db_table in db_schemas:
        schema_part = db_table.split('.')[0]
        if schema_part in ['stg', 'marts'] and db_table not in yml_schemas:
            discrepancies.append(f"Table '{db_table}' found in database but not in YML.")

    # Compare columns for common tables
    for table_name, yml_cols in yml_schemas.items():
        if table_name in db_schemas:
            db_cols = db_schemas[table_name]

            # Check for columns in YML but not in DB
            for yml_col_name, yml_col_type in yml_cols.items():
                if yml_col_name not in db_cols:
                    discrepancies.append(f"Table '{table_name}': Column '{yml_col_name}' found in YML but not in database.")
                else:
                    # Compare data types
                    db_col_type = db_cols[yml_col_name]
                    # Normalize data types for comparison
                    if yml_col_type == 'integer' and db_col_type == 'integer':
                        pass # Match
                    elif yml_col_type == 'numeric' and db_col_type == 'numeric':
                        pass # Match
                    elif yml_col_type == 'timestamp without time zone' and db_col_type == 'timestamp without time zone':
                        pass # Match
                    elif yml_col_type == 'character varying' and db_col_type == 'character varying':
                        pass # Match
                    else:
                        if yml_col_type != db_col_type:
                            discrepancies.append(f"Table '{table_name}', Column '{yml_col_name}': Data type mismatch. YML: '{yml_col_type}', DB: '{db_col_type}'.")

            # Check for columns in DB but not in YML
            for db_col_name in db_cols:
                if db_col_name not in yml_cols:
                    discrepancies.append(f"Table '{table_name}': Column '{db_col_name}' found in database but not in YML.")
    return discrepancies

yml_schemas = parse_yml_schemas(stg_schema_yml_content, marts_schema_yml_content)
db_schemas = parse_db_results(db_query_results)
discrepancies = compare_schemas(yml_schemas, db_schemas)

if discrepancies:
    print("Schema discrepancies found:")
    for d in discrepancies:
        print(f"- {d}")
else:
    print("No schema discrepancies found between YML and database for stg and marts schemas.")
