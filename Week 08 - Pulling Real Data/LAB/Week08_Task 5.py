import requests

try:
    requests.get("https://httpbin.org/delay/5", timeout=2)
except requests.exceptions.Timeout:
    print("The request timed out!")

def get_with_retry(url, attempts=3):
    for i in range(attempts):
        try:
            response = requests.get(url, timeout=2)
            return response
        except requests.exceptions.Timeout:
            print(f"Attempt {i + 1} timed out, trying again...")
            
    print("Failed after 3 attempts, giving up.")
    return None

get_with_retry("https://httpbin.org/delay/5")