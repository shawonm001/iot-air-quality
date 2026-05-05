from azure.iot.device import IoTHubDeviceClient, Message
import random
import time
import json  

CONNECTION_STRING = "HostName=jalal-iothub.azure-devices.net;DeviceId=device1;SharedAccessKey=49gvVfJ9fapqEWHiXzaD4S0BK322tk2BaGAUY9+r4dM="

client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)

print("Connected to Azure IoT Hub")

while True:
    temperature = round(random.uniform(20, 30), 2)
    humidity = round(random.uniform(40, 70), 2)
    gas = round(random.uniform(200, 400), 2)

    data = {
        "temperature": temperature,
        "humidity": humidity,
        "gas": gas
    }

    message = Message(json.dumps(data))   # ✅ fixed

    client.send_message(message)

    print("Sent:", data)

    time.sleep(5)