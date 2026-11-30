import mysql.connector
import traceback
import faulthandler

faulthandler.enable()

print("1. Python started", flush=True)

try:
    print("2. Connector imported", flush=True)
    print("3. Connecting to MySQL...", flush=True)

    connection = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="root",
        connection_timeout=5,
        use_pure=True
    )

    print("4. MySQL connected successfully!", flush=True)

    connection.close()
    print("5. Connection closed", flush=True)

except BaseException as error:
    print("CONNECTION FAILED", flush=True)
    print("Error type:", type(error).__name__, flush=True)
    print("Error details:", repr(error), flush=True)
    traceback.print_exc()

finally:
    print("6. Test completed", flush=True)  