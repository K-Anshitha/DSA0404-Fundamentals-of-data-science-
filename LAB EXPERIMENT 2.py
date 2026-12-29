

data = [
    ("Traffic Camera Video", "Unstructured", "Volume", "HDFS"),
    ("Complaint Emails", "Unstructured", "Variety", "MongoDB"),
    ("Bus GPS Pings", "Semi-structured", "Velocity", "Kafka"),
    ("Property Tax Database", "Structured", "Volume", "MySQL"),
    ("Bus Route Network", "Structured", "Variety", "Neo4j"),
    ("Social Media Posts", "Unstructured", "Veracity", "MongoDB"),
    ("Air Quality Logs", "Semi-structured", "Velocity", "Spark"),
    ("Helpline Recordings", "Unstructured", "Volume", "HDFS"),
    ("Parking Transactions", "Structured", "Velocity", "Kafka"),
    ("Scanned Land Documents", "Unstructured", "Veracity", "HDFS")
]

print("SMART CITY DATA CLASSIFICATION\n")

print("Data Source | Facet | Challenge | Technology")

for item in data:
    print(item[0], "|", item[1], "|",
          item[2], "|", item[3])
