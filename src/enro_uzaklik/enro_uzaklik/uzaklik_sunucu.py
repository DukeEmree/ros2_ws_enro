#!/usr/bin/env python3
import rclpy
import math
from rclpy.node import Node
from enro_interfaces.srv import UzaklikKontrol
from std_msgs.msg import Float64

class CustomServiceServerNode(Node):
    def __init__(self):
        super().__init__("uzaklik_sunucu")

        self.server_ = self.create_service(
            UzaklikKontrol,
            "/enro/uzaklik_kontrol",
            self.callback_uzaklik_kontrol
        )
        self.publisher_ = self.create_publisher(Float64,"/enro/hedef_uzakligi",10)

    def callback_uzaklik_kontrol(self, request: UzaklikKontrol.Request, response: UzaklikKontrol.Response):
        
        
        response.sum = request.a + request.b

        dx = request.hedef_x - request.robot_x 
        dy = request.hedef_y - request.robot_y
        uzaklik = math.sqrt((dx^2 + dy^2))

        if uzaklik <=0:
            response.basarili= False
            response.uzaklik_m= 0
            response.hedefe_yakin = False
            response.aciklama = "Hedefe yakınlık 0 veya negatif çıktı. Dikkatli olun!"
            return response

        
        if request.yakinlik_esigi_m >= uzaklik:
            response.basarili= True
            response.uzaklik_m= uzaklik
            response.hedefe_yakin = True
            response.aciklama = "Hedefe yakın"
            self.publisher_.publish(uzaklik)
            return response
        else:
            response.basarili= False
            response.uzaklik_m= uzaklik
            response.hedefe_yakin = False
            response.aciklama = "Hedefe yakın değilsiniz."
            return response


def main(args=None):
    rclpy.init(args=args)
    node = CustomServiceServerNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()