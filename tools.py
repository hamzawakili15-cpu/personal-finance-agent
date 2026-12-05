from langchain.tools import tool
from database import get_connection


@tool
def add_expense(amount: float, category: str, description: str) -> str:
    """Add a new expense to the personal finance database."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO expenses (amount, category, description) VALUES (?, ?, ?)",
        (amount, category, description),
    )
    connection.commit()
    connection.close()
    return f"Successfully added ${amount} for {category}: {description}"


@tool
def get_expenses() -> str:
    """Get all expenses saved in the personal finance database."""

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, amount, category, description, created_at
        FROM expenses
        ORDER BY created_at DESC
    """)

    expenses = cursor.fetchall()

    connection.close()

    if not expenses:
        return "No expenses found."

    result = "Expenses:\n"

    for expense in expenses:
        result += (
            f"ID: {expense[0]} | "
            f"Amount: ${expense[1]} | "
            f"Category: {expense[2]} | "
            f"Description: {expense[3]} | "
            f"Date: {expense[4]}\n"
        )

    return result



@tool 
def calculate_total(category: str = "") ->str:
    """Calculate the total of amount spent.
    if category is provided, calculate the total for that category only.
    """
    connection = get_connection()
    cursor = connection.cursor()

    if category:
        cursor.execute("""SELECT SUM(amount) FROM expenses
              WHERE LOWER(category) = LOWER(?) """, (category,))
    else:
        cursor.execute("""SELECT SUM(amount) FROM expenses""")   

    total = cursor.fetchone()[0]
    connection.close()

    if total is None:
        total = 0

    if category:
        return f"Total amount spent on {category}: ${total:.2f}"

    return f"Total expenses: ${total:.2f}"



