import mysql.connector
from config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME


def get_connection():
    connection = mysql.connector.connect(
        host=DB_HOST,
        port=int(DB_PORT),
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )
    return connection


def save_prediction(
    image_name,
    lane1_count,
    lane2_count,
    lane3_count,
    lane4_count,
    lane1_signal,
    lane2_signal,
    lane3_signal,
    lane4_signal,
    total_vehicles
):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO traffic_logs (
        image_name,
        lane1_count,
        lane2_count,
        lane3_count,
        lane4_count,
        lane1_signal,
        lane2_signal,
        lane3_signal,
        lane4_signal,
        total_vehicles
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        image_name,
        lane1_count,
        lane2_count,
        lane3_count,
        lane4_count,
        lane1_signal,
        lane2_signal,
        lane3_signal,
        lane4_signal,
        total_vehicles
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

def get_all_predictions():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM traffic_logs
    ORDER BY created_at DESC
    """

    cursor.execute(query)

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data

def get_statistics():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        COUNT(*) AS total_images,
        SUM(total_vehicles) AS total_vehicles,
        AVG(total_vehicles) AS average_vehicles,
        MAX(total_vehicles) AS highest_traffic,
        MIN(total_vehicles) AS lowest_traffic
    FROM traffic_logs
    """

    cursor.execute(query)

    data = cursor.fetchone()

    cursor.close()
    conn.close()

    return data

def get_latest_prediction():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM traffic_logs
    ORDER BY id DESC
    LIMIT 1
    """

    cursor.execute(query)

    data = cursor.fetchone()

    cursor.close()
    conn.close()

    return data