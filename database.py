import sqlite3

# Connect to database
connection = sqlite3.connect("database/exam.db")

# Create cursor
cursor = connection.cursor()

# Create warnings table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS warnings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    warning_type TEXT,
    timestamp TEXT
)
""")

# Save changes
connection.commit()

print("Database Ready")

# Close connection
connection.close()