import sys

import rclpy
from rclpy.node import Node

from base7_interfaces.srv import ConvertToBase7


class Base7Client(Node):
    def __init__(self):
        super().__init__('base7_client')

        self.client = self.create_client(
            ConvertToBase7,
            'convert_to_base7'
        )

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service...')

    def send_request(self, decimal_number):
        request = ConvertToBase7.Request()
        request.decimal_number = decimal_number

        future = self.client.call_async(request)

        rclpy.spin_until_future_complete(self, future)

        return future.result()


def main(args=None):
    rclpy.init(args=args)

    node = Base7Client()

    if len(sys.argv) > 1:
        decimal_number = int(sys.argv[1])
    else:
        decimal_number = 100

    response = node.send_request(decimal_number)

    node.get_logger().info(
        f'Decimal number: {decimal_number} | Base 7 number: {response.base7_number}'
    )

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
