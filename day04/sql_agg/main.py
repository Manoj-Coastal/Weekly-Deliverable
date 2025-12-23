from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db

app = FastAPI(title="Dashboard Statistics API")

@app.get("/dashboard/stats")
def get_dashboard_stats(db: Session = Depends(get_db)):
    query = text("""
        SELECT
            COUNT(*) AS total_orders,
            SUM(amount) AS total_revenue,
            AVG(amount) AS average_order_value
        FROM orders
    """)
    result = db.execute(query).fetchone()

    return {
        "total_orders": result.total_orders,
        "total_revenue": float(result.total_revenue),
        "average_order_value": float(result.average_order_value)
    }
