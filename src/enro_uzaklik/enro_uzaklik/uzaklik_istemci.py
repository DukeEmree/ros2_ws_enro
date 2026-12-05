#!/usr/bin/env python3
from functools import partial
import rclpy
from rclpy.node import Node
from enro_interfaces.srv import UzaklikKontrol
from std_msgs.msg import Float64


class UzaklikIstemciNode(Node):
    def __init__(self):
        # Node adı
        super().__init__("uzaklik_istemci")

        # Servis istemcisi oluşturuyoruz
        self.client_ = self.create_client(UzaklikKontrol, "/enro/uzaklik_kontrol")

        # Publisher'a subscribe oluyoruz
        self.subscriber_ = self.create_subscription(Float64, "/enro/hedef_uzakligi",self.callback_subscriber,10)


    # Servise istek atmak için fonksiyon
    def call_uzaklik_kontrol(self, robot_x, robot_y,hedef_x,hedef_y,yakinlik_esigi_m):
        request = UzaklikKontrol.Request()
        request.robot_x=robot_x
        request.robot_y=robot_y
        request.hedef_x=hedef_x
        request.hedef_y=hedef_y
        request.yakinlik_esigi_m=yakinlik_esigi_m

        while not self.client_.wait_for_service(timeout_sec=1.0):
             self.get_logger().info("Servis bekleniyor...")

        # servise çağrı yapıyor cevap gelince de fonksiyon çalıştırıyor
        self.client_.call_async(request).add_done_callback(self.callback_call_uzaklik_kontrol)

    def callback_call_uzaklik_kontrol(self, future):
        
        response = future.result()

        #sonucu bastırma
        self.get_logger().info(str(response))
        return

    # publish edilen değer subscriber'a gelince çalışan fonksiyon
    def callback_subscriber(self,msg:Float64):
        self.get_logger().info(f'Gelen deger: {msg.data}')
        return 
       


def main(args=None):
    rclpy.init(args=args)
    node = UzaklikIstemciNode()

    # denemek için servise istek
    node.call_uzaklik_kontrol(0.0, 0.0, 3.0, 4.0, 5.0)
    node.call_uzaklik_kontrol(0.0, 0.0, 3.0, 4.0, 4.0)
    node.call_uzaklik_kontrol(2.0, 3.0, 2.0, 3.0, 1.0)
    node.call_uzaklik_kontrol(-1.0, -1.0, 2.0, 3.0, 5.0)
    node.call_uzaklik_kontrol(0.0, 0.0, 1.0, 1.0, 0.0)

    # Yanıt gelene kadar düğümü canlı tut
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()