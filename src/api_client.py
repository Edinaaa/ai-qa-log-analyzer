import requests

def get_zahtjev():
    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts/1",
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        return {"error": "Request timed out."}
        # ovdje obradi timeout

    except requests.exceptions.ConnectionError:
        return {"error": "Connection error occurred."}      
        # ovdje obradi problem s konekcijom

    except requests.exceptions.HTTPError:
        return {"error": f"HTTP error occurred: {response.status_code}."}
        # ovdje obradi HTTP grešku