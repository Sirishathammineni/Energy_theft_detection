import sqlite3

# =========================
# DATABASE CONNECTION
# =========================

connection = sqlite3.connect(

    "energy_theft.db",

    check_same_thread=False

)

cursor = connection.cursor()

# =========================
# CREATE TABLE
# =========================

cursor.execute(
    """

    CREATE TABLE IF NOT EXISTS predictions (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        usage REAL,
        voltage REAL,
        current REAL,
        power REAL,

        prediction TEXT,
        probability REAL,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )

    """
)

connection.commit()

# =========================
# SAVE PREDICTION
# =========================

def save_prediction(

    usage,
    voltage,
    current,
    power,
    prediction,
    probability

):

    cursor.execute(
        """

        INSERT INTO predictions (

            usage,
            voltage,
            current,
            power,
            prediction,
            probability

        )

        VALUES (?, ?, ?, ?, ?, ?)

        """,

        (

            usage,
            voltage,
            current,
            power,
            prediction,
            probability

        )
    )

    connection.commit()

# =========================
# FETCH PREDICTIONS
# =========================

def get_all_predictions():

    cursor.execute(
        """

        SELECT *

        FROM predictions

        ORDER BY created_at DESC

        """
    )

    return cursor.fetchall()