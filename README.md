# azure-bus-service

A small Python project for learning **Azure Service Bus** with topics and subscriptions, using the async `azure-servicebus` SDK.

## What's inside

| File | What it does |
|---|---|
| `send.py` | Sends messages to a topic in three ways: one message, a list of 5 messages, and a batch of 30 messages. |
| `recv.py` | Receives messages from a subscription until no new message arrives for 5 seconds, and marks each one as completed. |
| `bus_connection.ipynb` | The same send and receive code as a Jupyter notebook, to test step by step. |

## Setup

1. Install the dependencies with [uv](https://docs.astral.sh/uv/):
   ```bash
   uv sync
   ```
2. Create a `.env` file in the project folder:
   ```env
   PRIMARY_CONNECTION_STRING=Endpoint=sb://<your-namespace>.servicebus.windows.net/;SharedAccessKeyName=...;SharedAccessKey=...
   TOPIC_NAME=<your-topic>
   SUBSCRIPTION_NAME_ONE=<your-subscription>
   ```
   If a value is missing, the scripts ask you to type it.

## Usage

```bash
uv run send.py   # send 36 messages to the topic
uv run recv.py   # read them from the subscription
```

> `.env` is in `.gitignore`. Never commit your connection string.
