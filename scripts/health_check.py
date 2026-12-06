import requests
import sys

url = sys.argv[1]

try:
    response = requests.get(url, timeout=5)

    if response.status_code == 200:
        print("Application is running")
        sys.exit(0)
    else:
        print("Application is unhealthy")
        sys.exit(1)

except requests.RequestException as error:
    print(f"Connection failed: {error}")
    sys.exit(1)
