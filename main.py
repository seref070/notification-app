from plyer import notification
import time

def bildirim_gonder(mesaj, sure=10):
    notification.notify(
        message=mesaj,
        app_name="Geri Bildirim Uygulamam",
        timeout=sure,
    )



mesaj = input("Mesaj Giriniz: ")

bildirim_gonder(mesaj)

print("Bildirim Gönderildi")


