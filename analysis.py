
import sqlite3
import csv

# Connect to the database
connection = sqlite3.connect("data/monitoring.db")
cursor = connection.cursor()

# Calculate website statistics
cursor.execute("""
SELECT
    website_name,
    COUNT(*),
    SUM(CASE WHEN status = 'UP' THEN 1 ELSE 0 END),
    SUM(CASE WHEN status = 'HTTP_ERROR' THEN 1 ELSE 0 END),
    SUM(CASE WHEN status = 'DOWN' THEN 1 ELSE 0 END),
    ROUND(AVG(response_time_ms), 2)
FROM checks
GROUP BY website_name
ORDER BY website_name
""")

rows = cursor.fetchall()
connection.close()

# Save analysis into a CSV file
with open("reports/website_analysis.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Website",
        "Total Checks",
        "UP",
        "HTTP Errors",
        "DOWN",
        "UP Percentage",
        "Average Response Time (ms)"
    ])

    for name, total, up, errors, down, avg in rows:
        percentage = round((up / total) * 100, 2)
        writer.writerow([
            name, total, up, errors, down, percentage, avg
        ])

# Display results
print("WEBSITE ANALYSIS COMPLETED!\n")

for name, total, up, errors, down, avg in rows:
    percentage = round((up / total) * 100, 2)

    print(name)
    print("Total Checks:", total)
    print("UP:", up)
    print("HTTP Errors:", errors)
    print("DOWN:", down)
    print("UP Percentage:", percentage, "%")
    print("Average Response Time:", avg, "ms")
    print("-----------------------------")

print("\nAnalysis saved to reports/website_analysis.csv")
