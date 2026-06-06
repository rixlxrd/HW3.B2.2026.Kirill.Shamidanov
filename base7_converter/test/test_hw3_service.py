import subprocess
import time

import rclpy
from rclpy.node import Node

from base7_interfaces.srv import ConvertToBase7


def test_hw3_service_converts_decimal_to_base7():
    server_process = subprocess.Popen(
        ['ros2', 'run', 'base7_converter', 'base7_server']
    )

    time.sleep(3.0)

    rclpy.init()

    node = Node('test_hw3_service_node')

    client = node.create_client(
        ConvertToBase7,
        'convert_to_base7'
    )

    assert client.wait_for_service(timeout_sec=5.0)

    request = ConvertToBase7.Request()
    request.decimal_number = 100

    future = client.call_async(request)

    rclpy.spin_until_future_complete(node, future, timeout_sec=5.0)

    response = future.result()

    node.destroy_node()
    rclpy.shutdown()

    server_process.terminate()
    server_process.wait()

    assert response is not None
    assert response.base7_number == '202'
