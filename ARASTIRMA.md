### ROS 2: Nedir, robot yazılımında neden kullanılır?

ROS2 açılımı robot operating systemdir, bir frameworktür içinde farklı kütüphaneler ve geliştirme araçları bulunur. Normalde programlarda satırlar yukarıdan aşağıya doğru sırayla okunur, ROS'ta her bir node bağımsız şekilde çalışır ve her biri kendi başına çalıştırılabilir minik bir programdır. Bu sayede bir subsystemde meydana gelen çökme ve hata bütün robotun kullanılmaz hale gelmesini engeller, veri akışı stabil kalır. Aynı zamanda ölçeklenebilirlik sağlar, farklı geliştiricilerin birlikte çalışmasını kolaylaştırır ve kodun okunabilirliğini arttırır. ROS'tan öncede benzer sorunları çözmeye çalışan projeler vardı, ancak hiçbiri ros gibi standart olamadı.

### Çalışma düzeni: Workspace, package ve node ne işe yarar?
workspace projenin bütün dosyalarının olduğu dizindir, ana geliştirme klasörümüzdür kalan her şey workspace altında bulunur.
package içinde proje dosyalarımızın bulunduğu derlenebilir klasördür, kodu parçalara bölerek kodun okunabilirliğini ve ölçeklenebilirliğini arttırır.
Node çalıştırılabilir minik bir subsystemdir. Her node birbirinden bağımsızdır ve her birinin tek bir görevi vardır. 

### Mesajlaşma: Topic, message, publisher ve subscriber nasıl ilişkilidir?
Topic mesajı paylaştığımız kanaldır, bütün iletişim bu kanal üzerinden gerçekleşir. Radyo frekansına benzetebiliriz. Publisher bir message paylaştığında bunu topic üzerinden paylaşır ancak kimin aldığı ya da kullandığıyla ilgilenmez tek görevi paylaşmaktır. Subscribersa topic üzerinden paylaşılan message'ı alıp kullanır. hem subscriber hem publisher birbirinden bağımsızdır.

### İstek ve yanıt: Service, client, request ve response nedir?
Service tek seferlik görevler için kullanılır client tarafından bir istek(request) gönderilince kendisi programlanan görevleri yaptıktan sonra geri bir yanıt(response) gönderir. Kısa, hızlı yanıt alabilecek bir sistem kurmamızı sağlar. Action'dan farklı olarak anlık işlemler için uygundur, feedback vermez ve iptal edilemez.

### Uzun görevler: Action, goal, feedback ve result ne zaman kullanılır?

Action yapısı uzun, birden fazla aşaması olan görevlerde kullanılır. Örneğin a noktasından b noktasına çarpmadan gidebilmeyi action ile sağlarız. Servisden farklı olarak belli aralıklarla geri bildirim veren, uzun süreli işlerde kullanılır .

### Diğer temel araçlar: Parameter, launch ve ros2 komutları ne sağlar?

Parameter ros'ta değişken tutmamızı sağlar. Bir değeri değiştirmek istediğimizde her seferinde koda müdahale etmek yerine parameter'i değiştirmemiz yeterli olur. Örnek olarak kameranın fps ve çözünürlüğü değiştirmek istediğimizde bunu kolayca yapabiliriz.

Proje büyüdüğünde yüzlerce node ve birçok paket olabilir. Bunları belli bir sırayla başlatmamızda gerekecek durumlarda olacaktır. Her şeyi tek tek el ile yapmak imkansız olurdu bu yüzden launch dosyalarını kullanırız. Launch dosyaları projede istediğimiz sırayla, parametrelerle projeyi ayağa kaldırmamıza yardım eder.

ros2 komutunu terminalden herhangi bir araç, dosya çalıştırmak istediğimizde kullanılır. Çeşitli araçların başlatılması, projenin derlenmesi, hata ayıklama yapılması gibi işlemlerde bize yardımcı olur.

### Topic, service ve action karşılaştırması

Topic bir verinin sürekli yayınından sorumludur sürekli bir yayındır. Örneğin araç hızının yayınlanmasını topic ile yaparız çünkü sürekli yayın gerektirir.

Service'i anlık tek seferlik yanıt almak istediğimizde, veri göndermemiz gerektiğinde kullanırız. Batarya durumunun sorgulanması, uzaklık hesabı, motorların durdurulması gibi işlemler için idealdir. 

Action'ı süreç gerektiren işlerde kullanırız, feedbackler ile sürekli değişen dinamik bir sistemdir. Örneğin engellerin olduğu bir arazide a noktasından b noktasına gitmek, navigasyonu hesaplamak action işidir çünkü şartlar değişebilir, geri bildirim gerekebilir ve uzun bir süreçtir.