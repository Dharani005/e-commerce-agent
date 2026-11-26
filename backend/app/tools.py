"""
tools.py  <-- YOU write the missing parts of this file during the workshop.

THE FUNCTIONS: the Python code that does the real work (reads the database,
does the maths). Only our backend runs these. The model never sees this file.

Every tool has three parts, each in its own file:

    1. tools.py          the FUNCTION      what our backend runs     <- this file
    2. tool_schemas.py   the SCHEMA        what the model reads
    3. tool_registry.py  the REGISTRATION  connects 1 and 2

HOW IT WORKS
Each step has a starting outline. Comments marked  TASK 3A, TASK 3B, ...  say
what code to write there, and  return ...  is a placeholder to replace.
Search for "TASK 3" (then "TASK 4", "TASK 5"). Save, then run
python check.py <step>  to see what's still missing.
"""
from app.database import get_connection


# ----------------------------------------------------------------------
# STEP 3: search_products
# ----------------------------------------------------------------------

def search_products(query: str = "", category: str = "", max_price: float | None = None,rating: float|None = None) -> dict:
    """Find products in the catalog. Every filter is optional."""
    sql = "SELECT id, name, category, price, rating, stock FROM products WHERE 1=1"
    params = []

    # Every keyword must appear in the product's name, description or tags.
    for word in (query or "").lower().split():
        sql += " AND (LOWER(name) LIKE ? OR LOWER(description) LIKE ? OR LOWER(tags) LIKE ?)"
        params += [f"%{word}%"] * 3

    if category:
        sql += " AND category = ?"
        params.append(category.lower())

    if max_price is not None:
        sql += " AND price <= ?"
        params.append(float(max_price))

    if rating is not None:
        sql += " AND rating >= ?"
        params.append(float(rating))

    sql += " ORDER BY price ASC LIMIT 5"  # cheapest first, at most 5 results

    with get_connection() as conn:
        rows = conn.execute(sql, params).fetchall()

    products = [
        {
            "id": row["id"],
            "name": row["name"],
            "category": row["category"],
            "price": row["price"],
            "rating": row["rating"],
            "in_stock": row["stock"] > 0,
        }
        for row in rows
    ]

    if not products:
        return {
            "count": 0,
            "products": [],
            "message": "No matching products. Try fewer keywords or a higher max_price.",
        }
    return {"count": len(products), "products": products}


# ----------------------------------------------------------------------
# STEP 4: check_order
# ----------------------------------------------------------------------

def check_order(order_id: str) -> dict:
    """Look up one order by its ID, e.g. ORD1024."""
    # TASK 4A: tidy up order_id, so " ord1024 " becomes "ORD1024".
    order_id = order_id.strip().upper()

    with get_connection() as conn:
        row = conn.execute(
            "SELECT order_id, order_date, items, total, status, estimated_delivery "
            "FROM orders WHERE order_id = ?",
            (order_id,),
        ).fetchone()

    if row is None:
        return {
            "found": False,
            "order_id": order_id,
            "message": f"No order found with ID {order_id}.",
        }

    return {
        "found": True,
        "order_id": row["order_id"],
        "status": row["status"],
        "order_date": row["order_date"],
        "estimated_delivery": row["estimated_delivery"],
        "items": row["items"],
        "total": row["total"],
    }

# ----------------------------------------------------------------------
# STEP 5: calculate_discount
# ----------------------------------------------------------------------

def calculate_discount(price: float, discount_percent: float) -> dict:
    """Apply a percentage discount to a price."""
    # TASK 5A: make sure both inputs are numbers.
    try:
        price = float(price)
        discount_percent = float(discount_percent)
    except ValueError:
        return {"error": "Price and discount_percent must be numbers."} 
    # TASK 5B: refuse inputs that make no sense.
    if price < 0 or discount_percent < 0 or discount_percent > 100:
        return {"error": "Price must be non-negative and discount_percent must be between 0 and 100."}
    # TASK 5C: work out the discount and the final price.
    discount_amount = price * (discount_percent / 100)
    final_price = price - discount_amount
    # TASK 5D: return the result.
    return {
        "original_price": price,
        "discount_percent": discount_percent,
        "discount_amount": discount_amount,
        "final_price": final_price
    }
