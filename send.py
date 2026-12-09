import asyncio
from azure.servicebus.aio import ServiceBusClient
from azure.servicebus import ServiceBusMessage

import os, getpass
from dotenv import load_dotenv

load_dotenv(override=True)   # reads .env into os.environ

def _set_env(var: str):
    if not os.environ.get(var):
        os.environ[var] = getpass.getpass(f"{var}: ")

_set_env("PRIMARY_CONNECTION_STRING")
_set_env("TOPIC_NAME")

NAMESPACE_CONNECTION_STR = os.environ["PRIMARY_CONNECTION_STRING"].strip()
TOPIC_NAME = os.environ["TOPIC_NAME"].strip()

# add a method to send a single message
async def send_single_message(sender):
    message=ServiceBusMessage("Single Message")
    await sender.send_messages(message)
    print(" Sent a single message")

#method to send multiple messages
async def send_multiple_messages(sender):
    messages=[ServiceBusMessage("Message in list") for _ in range(5)]
    await sender.send_messages(messages)
    print("Send list of 5 messages")

#Method to send a batch of messages
async def send_batch_messages(sender):
    #create batch of messages
    batch_messages = await sender.create_message_batch()
    for i in range(30):
        try:
            #add message to the batch
            batch_messages.add_message(ServiceBusMessage("Message inside a ServiceBusMessageBatch"))
        except ValueError:
            # ServiceBusMessageBatch object reaches max_size.
            # New ServiceBusMessageBatch object can be created here to send more data
            break
    # Send the batch of messages to the topic
    await sender.send_messages(batch_messages)
    print(f"Sent a batch of {len(batch_messages)} messages")

async def run():
    # create a Service Bus client using the connection string
    async with ServiceBusClient.from_connection_string(
        conn_str=NAMESPACE_CONNECTION_STR,
        logging_enable=True) as servicebus_client:
        # Get a Topic Sender object to send messages to the topic
        sender = servicebus_client.get_topic_sender(topic_name=TOPIC_NAME)
        async with sender:
            # Send one message
            await send_single_message(sender)
            # Send a list of messages
            await send_multiple_messages(sender)
            # Send a batch of messages
            await send_batch_messages(sender)

asyncio.run(run())
print("Done sending messages")
print("-----------------------")