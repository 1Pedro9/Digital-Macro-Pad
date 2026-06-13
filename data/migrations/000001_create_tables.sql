CREATE TABLE macro (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    image_type INTEGER,
    content TEXT,
    script TEXT,
    date_created TIMESTAMP default CURRENT_TIMESTAMP,
    date_updated TIMESTAMP default CURRENT_TIMESTAMP
)
