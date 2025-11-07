import requests

def fetch_url(payload):
    url = payload if isinstance(payload, str) else payload.get('url')
    if not url:
        return 'No URL provided'
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status() # Raise an exception for bad status codes
        # We'll take the first 5000 characters to avoid overloading the context
        return r.text[:5000]
    except requests.exceptions.RequestException as e:
        return f'Fetch error: {e}'
