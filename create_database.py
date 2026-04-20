import sqlite3
from datetime import datetime

# Create and connect to the database
db_path = 'd:\\1680705017\\week13\\flowers_Store\\flowers_store.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Drop existing tables if they exist (for fresh start)
cursor.execute('DROP TABLE IF EXISTS Flowers')
cursor.execute('DROP TABLE IF EXISTS Categories')

# Create Categories table (Secondary table)
cursor.execute('''
    CREATE TABLE Categories (
        category_id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_name VARCHAR(100) NOT NULL UNIQUE,
        description TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
''')

# Create Flowers table (Main table with FK to Categories)
cursor.execute('''
    CREATE TABLE Flowers (
        flower_id INTEGER PRIMARY KEY AUTOINCREMENT,
        flower_name VARCHAR(150) NOT NULL,
        category_id INTEGER NOT NULL,
        price DECIMAL(10, 2) NOT NULL,
        quantity_in_stock INTEGER DEFAULT 0,
        description TEXT,
        color VARCHAR(50),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (category_id) REFERENCES Categories(category_id)
    )
''')

# Insert sample data into Categories table
categories_data = [
    ('Rose', 'Beautiful red and pink roses, perfect for romantic occasions'),
    ('Tulip', 'Colorful spring flowers available in various colors'),
    ('Sunflower', 'Bright and cheerful yellow sunflowers'),
    ('Lily', 'Elegant lilies suitable for decorations and gifts'),
    ('Daisy', 'Simple and charming white daisies')
]

cursor.executemany('''
    INSERT INTO Categories (category_name, description)
    VALUES (?, ?)
''', categories_data)

# Insert sample data into Flowers table
flowers_data = [
    ('Red Rose Premium', 1, 50.00, 15, 'Premium quality red roses from imported gardens', 'Red'),
    ('Pink Rose Deluxe', 1, 45.00, 20, 'Soft pink roses perfect for weddings', 'Pink'),
    ('Yellow Tulip', 2, 35.00, 25, 'Bright yellow tulips for spring arrangements', 'Yellow'),
    ('Purple Tulip Elite', 2, 40.00, 18, 'Royal purple tulips with long stems', 'Purple'),
    ('Sunflower Golden', 3, 30.00, 30, 'Large golden sunflowers for outdoor decoration', 'Yellow'),
]

cursor.executemany('''
    INSERT INTO Flowers (flower_name, category_id, price, quantity_in_stock, description, color)
    VALUES (?, ?, ?, ?, ?, ?)
''', flowers_data)

# Commit changes
conn.commit()

# Display the created tables and data
print("=" * 80)
print("📋 DATABASE STRUCTURE AND DATA")
print("=" * 80)

# Display Categories table structure and data
print("\n✅ TABLE: Categories")
print("-" * 80)
cursor.execute("PRAGMA table_info(Categories)")
print("Column Structure:")
for row in cursor.fetchall():
    col_id, col_name, col_type, not_null, default_val, pk = row
    print(f"  • {col_name:20} → {col_type:15} (PK={pk}, NOT NULL={bool(not_null)})")

print("\nSample Data:")
cursor.execute("SELECT * FROM Categories")
for row in cursor.fetchall():
    print(f"  ID: {row[0]}, Name: {row[1]}, Description: {row[2]}")

# Display Flowers table structure and data
print("\n✅ TABLE: Flowers")
print("-" * 80)
cursor.execute("PRAGMA table_info(Flowers)")
print("Column Structure:")
for row in cursor.fetchall():
    col_id, col_name, col_type, not_null, default_val, pk = row
    fk_info = " (FOREIGN KEY → Categories)" if col_name == "category_id" else ""
    print(f"  • {col_name:20} → {col_type:15} (PK={pk}, NOT NULL={bool(not_null)}){fk_info}")

print("\nSample Data:")
cursor.execute('''
    SELECT f.flower_id, f.flower_name, c.category_name, f.price, f.quantity_in_stock, f.color
    FROM Flowers f
    JOIN Categories c ON f.category_id = c.category_id
''')
for row in cursor.fetchall():
    print(f"  ID: {row[0]}, Name: {row[1]}, Category: {row[2]}, Price: ฿{row[3]}, Stock: {row[4]}, Color: {row[5]}")

print("\n" + "=" * 80)
print("📁 Database saved as: flowers_store.db")
print("=" * 80)

# Close connection
conn.close()
