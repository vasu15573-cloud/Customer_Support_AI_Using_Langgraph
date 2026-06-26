import sqlite3

# Database Connection
conn = sqlite3.connect(
    "customer_memory.db",
    check_same_thread=False
)

cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS conversations(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id TEXT,
    query TEXT,
    response TEXT
)
""")

conn.commit()


# Save Conversation
def save_memory(state):

    cursor.execute(
        """
        INSERT INTO conversations
        (customer_id, query, response)
        VALUES (?, ?, ?)
        """,
        (
            state["customer_id"],
            state["query"],
            state["draft_response"]
        )
    )

    conn.commit()

    return state


# Recall Previous Conversation
def recall_memory(state):

    cursor.execute(
        """
        SELECT query
        FROM conversations
        WHERE customer_id = ?
        ORDER BY id DESC
        LIMIT 1
        """,
        (state["customer_id"],)
    )

    result = cursor.fetchone()

    if result:
        state["draft_response"] = (
            f"Your previous support issue was: {result[0]}"
        )
    else:
        state["draft_response"] = (
            "No previous support history found."
        )

    return state