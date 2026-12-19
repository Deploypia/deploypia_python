# Deploypia Python SDK

A Python client for Deploypia Storage. It uses `requests` only.

## API Documentation

For the underlying REST API, endpoints and authentication, see the official documentation:

- Examples: https://docs.deploypia.com/storage/api-examples/
- Storage API: https://docs.deploypia.com/storage/overview/

## Features

- File Management: Upload, list, move and delete files in folders.
- Picture Links: Build resized links with width, height, fit and format, with no network call.
- Signed Browser Uploads: Make a short-lived upload token for a browser, so the API key stays on the server.
- Error Handling: Non-success responses raise `DeploypiaApiError` with the HTTP status and the raw response body.

## API Key

Make an API key in the Deploypia dashboard under Settings, Account keys. It needs developer mode, which asks for a saved card.

## Installation

```bash
pip install deploypia-py
```

## Quick Start

### Initialize the Client

```python
import os
from deploypia import create_client

client = create_client(api_key=os.environ["DEPLOYPIA_KEY"], base_url="https://www.deploypia.com/api/v1")
```

`base_url` is optional and defaults to the address above.

### Upload a File

```python
f = client.storage.upload("cover.png", folder="blog")
print(f["id"], f["url"], f["size"], f["type"])
```

### List, Move and Delete

```python
page = client.storage.list(folder="blog", limit=20)
client.storage.move(f["id"], "archive")
client.storage.delete(f["id"])
```

### Build a Picture Link

```python
from deploypia import url

url(f["id"], w=400, h=300, fit="cover", format="webp")
```

### Make a Browser Upload Token

```python
token = client.storage.create_upload_token(folder="avatars", ttl_seconds=300)["token"]
```

Give only this token to the page.

## Error Handling

```python
from deploypia import DeploypiaApiError

try:
    client.storage.upload(b"...")
except DeploypiaApiError as error:
    print(error.status, error, error.body)
```

## Tests

```bash
pip install requests
python -m unittest discover -s deploypia/tests -t .
```

Set `DEPLOYPIA_TEST_KEY` to also run one live smoke test.

## License

MIT
