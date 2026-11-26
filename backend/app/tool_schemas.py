"""
tool_schemas.py  <-- YOU write the missing parts of this file during the workshop.

THE SCHEMAS: a description of each tool, written for the model. This is the
ONLY part of a tool the model ever sees. It tells the model:

    name         what the tool is called
    description  WHEN to use it (the model decides based on this text)
    parameters   which inputs to send, and in what format

Every tool has three parts, each in its own file:

    1. tools.py          the FUNCTION      what our backend runs
    2. tool_schemas.py   the SCHEMA        what the model reads      <- this file
    3. tool_registry.py  the REGISTRATION  connects 1 and 2

HOW IT WORKS
Replace each  ...  and write the parts marked  TASK 3E, TASK 3F, ...
Search for "TASK 3" (then "TASK 4", "TASK 5").
"""


# ----------------------------------------------------------------------
# STEP 3: search_products
# ----------------------------------------------------------------------

SEARCH_PRODUCTS_SCHEMA = {
    "type": "function",
    "function": {
        "name": "search_products",
        "description": (
            "Search the Demo Bazaar product catalog. Use this for any question about "
            "products, prices or stock. Returns up to 5 matches, cheapest first."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": (
                        "1-3 product keywords, e.g. 'wireless' or 'gaming'. "
                        "Do not include prices or words like 'cheap' or 'best'."
                    ),
                },
                "category": {
                    "type": "string",
                    "enum": ["headphones", "laptops", "smartphones",
                             "smartwatches", "speakers", "accessories"],
                    "description": "Product category to search in.",
                },
                "max_price": {
                    "type": "number",
                    "description": "Maximum price in rupees, e.g. 3000.",
                },
                "rating": {
                    "type": "number",
                    "description": "Minimum rating (1-5) to filter products.",
                },
            },
        },
    },
}



# ----------------------------------------------------------------------
# STEP 4: check_order
# ----------------------------------------------------------------------
CHECK_ORDER_SCHEMA = {
    "type": "function",
    "function": {
        "name": "check_order",
        "description": "Get the status and estimated delivery date of an order.",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "string",
                    "description": "The order ID, e.g. ORD1024.",
                },
            },
            "required": ["order_id"],
        },
    },
}



# ----------------------------------------------------------------------
# STEP 5: calculate_discount
# ----------------------------------------------------------------------

CALCULATE_DISCOUNT_SCHEMA = {
    "type": "function",
    "function": {
        "name": "calculate_discount",
        "description": "Calculate the discounted price of a product.",
        "parameters": {
            "type": "object",
            "properties": {
                "price": {
                    "type": "number",
                    "description": "The original price of the product.",
                },
                "discount_percent": {
                    "type": "number",
                    "description": "The discount percentage (0-100).",
                },
            },
            "required": ["price", "discount_percent"],
        },
    },
}
