import rclpy
from rclpy.node import Node

from base7_interfaces.srv import ConvertToBase7


class Base7Server(Node):
    def __init__(self):
        super().__init__('base7_server')

        self.service = self.create_service(
            ConvertToBase7,
            'convert_to_base7',
            self.convert_callback
        )

        self.get_logger().info('Base7 server started')

    def decimal_to_base7(self, number):
        if number == 0:
            return '0'

        sign = ''

        if number < 0:
            sign = '-'
            number = abs(number)

        digits = ''

        while number > 0:
            remainder = number % 7
            digits = str(remainder) + digits
            number = number // 7

        return sign + digits

    def convert_callback(self, request, response):
        decimal_number = request.decimal_number

        base7_number = self.decimal_to_base7(decimal_number)

        response.base7_number = base7_number

        self.get_logger().info(
            f'Request: {decimal_number} | Response: {base7_number}'
        )

        return response


def main(args=None):
    rclpy.init(args=args)

    node = Base7Server()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
