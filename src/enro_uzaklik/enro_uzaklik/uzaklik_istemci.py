#!/usr/bin/env python3
from functools import partial
import rclpy
from rclpy.node import Node
from enro_interfaces.srv import UzaklikKontrol
from std_msgs.msg import Float64


class CustomServiceClientNode(Node):
    def __init__(self):
        super().__init__("uzaklik_istemci")

        self.client_ = self.create_client(UzaklikKontrol, "/enro/uzaklik_kontrol")
        self.subscriber_ = self.create_subscription(Float64, "/enro/hedef_uzakligi",self.callback_subscriber,10)

    def call_uzaklik_kontrol(self, robot_x, robot_y,hedef_x,hedef_y,yakinlik_esigi_m):

        request = UzaklikKontrol.Request()
        request.robot_x=robot_x
        request.robot_y=robot_y
        request.hedef_x=hedef_x
        request.hedef_y=hedef_y
        request.yakinlik_esigi_m=yakinlik_esigi_m

    def callback_call_uzaklik_kontrol(self, future, request):
        response = future.result()
        return

    def callback_subscriber(self,msg:Float64):
        self.get_logger().info(f'Gelen deger: {msg.data}')
        return 
       


def main(args=None):
    rclpy.init(args=args)
    node = CustomServiceClientNode()

    node.call_uzaklik_kontrol(0,0,3,4,5)

    # Yanıt gelene kadar düğümü canlı tut
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()