import httpx

def fetch_post(post_id: int, transport: httpx.BaseTransport | None = None) -> dict:
    with httpx.Client(transport=transport, timeout=10.0) as client:
        response = client.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}")
    response.raise_for_status()
    return response.json()
