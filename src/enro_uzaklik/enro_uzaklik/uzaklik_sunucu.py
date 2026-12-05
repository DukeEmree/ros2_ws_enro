#!/usr/bin/env python3
import rclpy
import math
from rclpy.node import Node
from enro_interfaces.srv import UzaklikKontrol
from std_msgs.msg import Float64

class UzaklikSunucuNode(Node):
    def __init__(self):
        # node adı
        super().__init__("uzaklik_sunucu")

        # servis oluşturuyoruz
        self.server_ = self.create_service(
            UzaklikKontrol,
            "/enro/uzaklik_kontrol",
            self.callback_uzaklik_kontrol
        )

        # publisher oluşturuyoruz Float tipinde veri gönderecek
        self.publisher_ = self.create_publisher(Float64,"/enro/hedef_uzakligi",10)

    def callback_uzaklik_kontrol(self, request: UzaklikKontrol.Request, response: UzaklikKontrol.Response):

        # sonsuz sayı var mı kontrol
        if not (math.isfinite(request.yakinlik_esigi_m) and math.isfinite(request.hedef_x) and math.isfinite(request.hedef_y) and math.isfinite(request.robot_x) and math.isfinite(request.robot_y)):
            response.basarili= False
            response.uzaklik_m= 0.0
            response.hedefe_yakin = False
            response.aciklama = "Sonsuz sayılar olamaz. Dikkatli olun!"
            return response

        dx = request.hedef_x - request.robot_x 
        dy = request.hedef_y - request.robot_y

        # pisagor hesabı
        uzaklik = math.sqrt((dx**2 + dy**2))


        # yakınlık eşiği yanlış gönderilmişse uyarı
        if request.yakinlik_esigi_m <=0:
            response.basarili= False
            response.uzaklik_m= 0.0
            response.hedefe_yakin = False
            response.aciklama = "Hedefe yakınlık eşiği 0 veya negatif olamaz. Dikkatli olun!"
            return response

     
        # topicten publish edeceğimiz mesaj
        msg = Float64()
        msg.data = uzaklik
        self.publisher_.publish(msg)

        # yakın mıyız değil miyiz onun hesabı
        if request.yakinlik_esigi_m >= uzaklik:
            response.basarili= True
            response.uzaklik_m= uzaklik
            response.hedefe_yakin = True
            response.aciklama = "Hedefe yakın"
            
            return response
        else:
            response.basarili= True
            response.uzaklik_m= uzaklik
            response.hedefe_yakin = False
            response.aciklama = "Hedefe yakın değilsiniz."
            return response


def main(args=None):

    rclpy.init(args=args)
    node = UzaklikSunucuNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()