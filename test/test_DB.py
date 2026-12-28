import sqlite3

import pytest

@pytest.mark.parametrize("query",[('select * from Album')])
def test_sqlite(query):
    dataTables = sqlite3.connect("C:\\Users\\Nikitha\\AppData\\Roaming\\DBeaverData\\workspace6\\.metadata\\sample-database-sqlite-1\\Chinook.db")
    try:
        scripting = dataTables.cursor()
        scripting.execute(query)
        # result = scripting.fetchall()
        # result = scripting.fetchone()
        result = scripting.fetchmany(10)
        print(scripting.description)
        print(result)
        l1=[]

        # [(1, 'For Those About To Rock We Salute You', 1), (2, 'Balls to the Wall', 2), (3, 'Restless and Wild', 2), (4, 'Let There Be Rock', 1), (5, 'Big Ones', 3), (6, 'Jagged Little Pill', 4), (7, 'Facelift', 5), (8, 'Warner 25 Anos', 6), (9, 'Plays Metallica By Four Cellos', 7), (10, 'Audioslave', 8)]
        for i in result:
            if i[1]=='Balls to the Wall':
                l1.append(i[2])

        print(l1)
    finally:
        dataTables.close()

#pip install psycopg2-binary
#import psycopg2
# def test_postGress(query):
#     dataTables = psycopg2.connect(
#         host="localhost",
#         database="postgres",
#         port=5432,
#         user="postgres",
#         password="postgres"
#     )


#pip install snowflake-connector-python
#import snowflake.connector
# def test_snowflake(query):
#     dataTables = snowflake.connector.connect(
#         host="localhost",
#         database="snowflake",
#         port=5432,
#         user="snowflake",
#         password="snowflake",
#         warehouse="wh",
#         schema="Schemadata",
#         role="valeu"
#     )
