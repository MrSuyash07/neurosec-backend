import sqlite3

def save_scan(data):
    conn = sqlite3.connect("neurosec_cache.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY,
            filename TEXT,
            score INTEGER,
            verdict TEXT,
            time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute(
        "INSERT INTO history (filename, score, verdict) VALUES (?, ?, ?)",
        (data.get("filename"), data.get("risk_score"), data.get("verdict"))
    )

    conn.commit()
    conn.close()
