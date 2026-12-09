import os, getpass
from dotenv import load_dotenv
import asyncio
from azure.servicebus.aio import ServiceBusClient

load_dotenv(override=True)   # reads .env into os.environ

def _set_env(var: str):
    if not os.environ.get(var):
        os.environ[var] = getpass.getpass(f"{var}: ")

_set_env("PRIMARY_CONNECTION_STRING")
_set_env("TOPIC_NAME")
_set_env("SUBSCRIPTION_NAME_ONE")

NAMESPACE_CONNECTION_STR = os.environ["PRIMARY_CONNECTION_STRING"].strip()
TOPIC_NAME = os.environ["TOPIC_NAME"].strip()
SUBSCRIPTION_NAME = os.environ["SUBSCRIPTION_NAME_ONE"].strip()


async def run():
    async with ServiceBusClient.from_connection_string(
        conn_str=NAMESPACE_CONNECTION_STR,
        logging_enable=True) as servicebus_client:

        receiver = servicebus_client.get_subscription_receiver(topic_name=TOPIC_NAME,
                                                               subscription_name=SUBSCRIPTION_NAME,
                                                               max_wait_time=5)
        async with receiver:
            total = 0
            # Keep receiving until no message arrives for 5 seconds
            while True:
                receiver_msg = await receiver.receive_messages(max_wait_time=5, max_message_count=20)
                if not receiver_msg:
                    break
                for msg in receiver_msg:
                    print("Received:" + str(msg))
                    await receiver.complete_message(msg)
                    total += 1
            print(f"Received {total} messages in total")


asyncio.run(run())