
import sqlite3
import csv
import os

database_path = "data/monitoring.db"
csv_path = "reports/website_monitoring_dataset.csv"

os.makedirs("reports", exist_ok=True)

connection = sqlite3.connect(database_path)
cursor = connection.cursor()

cursor.execute("SELECT * FROM checks")
rows = cursor.fetchall()

columns = [description[0] for description in cursor.description]

with open(csv_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(rows)

connection.close()

print("CSV dataset exported successfully!")
print("Total records exported:", len(rows))
print("File location:", csv_path)
