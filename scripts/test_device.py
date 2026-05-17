import sys
import os
import time

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mobile_workers.driver_setup import get_android_driver

def test_connexion():
    mon_udid = "0558225036000807"
    driver = get_android_driver(device_name="MonTelephoneTest", udid=mon_udid)
    
    if driver:
        print("📱 Forçage de l'ouverture d'Instagram au premier plan...")
        driver.activate_app('com.instagram.lite')
        
        print("⏳ Pause de 10 secondes. Regarde ton écran...")
        time.sleep(10)
        driver.quit()
        print("🛑 Session Appium fermée proprement.")
    else:
        print("❌ Le test a échoué. Vérifie les logs au-dessus.")

if __name__ == "__main__":
    test_connexion()