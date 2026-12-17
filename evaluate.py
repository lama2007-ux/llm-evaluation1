
import sqlite3

def execute_sql(query):

    conn = sqlite3.connect(
        "file:data/students.db?mode=ro",
        uri=True
    )

    cursor = conn.cursor()

    try:
        query = query.strip().rstrip(";")

        if not query.lower().startswith("select"):
            raise ValueError("Only SELECT queries allowed")

        result = cursor.execute(query).fetchall()

        return result

    except Exception as e:
        print("SQL Error:", e)
        return None

    finally:
        conn.close()


def normalize_result(rows):

    if rows is None:
        return None

    normalized = []

    for row in rows:
        converted_row = tuple(
            round(value, 6) if isinstance(value, float) else value
            for value in row
        )

        normalized.append(converted_row)

    return sorted(normalized, key=repr)


def evaluate(generated_sql, expected_result):

    actual_result = execute_sql(generated_sql)

    print("DEBUG - Raw actual:", actual_result)
    print("DEBUG - Raw expected:", expected_result)

    if actual_result is None:
        return False

    actual = normalize_result(actual_result)
    expected = normalize_result(expected_result)

    print("DEBUG - Normalized actual:", actual)
    print("DEBUG - Normalized expected:", expected)

    return actual == expected