import pandas as pd
import sqlite3

c = sqlite3.connect('travel.db')
cursor = c.cursor()
cursor.executescript("""
DROP TABLE IF EXISTS destinations;
DROP TABLE IF EXISTS attractions;

CREATE TABLE destinations(ID INTEGER PRIMARY KEY, Name TEXT, Country TEXT, Climate TEXT, Rating FLOAT);
CREATE TABLE attractions(ID INTEGER, Attraction TEXT, Type TEXT, Entry_Fee FLOAT);

INSERT INTO destinations
VALUES
(1, 'Paris',    'France',  'Temperate', 4.8),
(2, 'Tokyo',    'Japan',   'Humid',     4.7),
(3, 'Cairo',    'Egypt',   'Arid',      4.3),
(4, 'New York', 'USA',     'Cold',      4.6),
(5, 'Sydney',   'Australia','Oceanic',  4.5),
(6, 'Machu',    'Peru',    'Highland',  4.9);

INSERT INTO attractions
VALUES
(1, 'Eiffel Tower',   'Monument', 25.0),
(2, 'Mount Fuji',     'Nature',   15.0),
(3, 'Pyramids',       'Heritage', 20.0),
(4, 'Central Park',   'Nature',    0.0),
(5, 'Opera House',    'Culture',  35.0),
(NULL, 'Colosseum',   'Heritage', 18.0);
""")

c.commit()

print('Travel database ready!')

tables = pd.read_sql("SELECT * FROM sqlite_master WHERE type='table';", c)
print(tables)

all_dest = pd.read_sql("SELECT * FROM destinations;", c)
print(all_dest)

all_attr = pd.read_sql("SELECT * FROM attractions;", c)
print(all_attr)

inner = pd.read_sql("""
SELECT destinations.Name, destinations.Country, attractions.Attraction, attractions.Type
FROM destinations
INNER JOIN attractions ON destinations.ID = attractions.ID;
""", c)
print(inner)

left = pd.read_sql("""
SELECT destinations.Name, destinations.Country, attractions.Attraction
FROM destinations
LEFT JOIN attractions ON destinations.ID = attractions.ID;
""", c)
print(left)

cross = pd.read_sql("""
SELECT destinations.Name, attractions.Attraction
FROM destinations
CROSS JOIN attractions
LIMIT 10;
""", c)
print(cross)

union = pd.read_sql("""
SELECT Name AS Label, 'Destination' AS Category FROM destinations
UNION
SELECT Attraction AS Label, 'Attraction' AS Category FROM attractions;
""", c)
print(union)

top_rated = pd.read_sql("SELECT * FROM destinations ORDER BY Rating DESC;", c)
print(top_rated)

avg_fee = pd.read_sql("SELECT AVG(Entry_Fee) FROM attractions;", c)
print(avg_fee)

free = pd.read_sql("SELECT * FROM attractions WHERE Entry_Fee = 0.0;", c)
print(free)

c.close()