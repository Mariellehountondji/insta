import sys
import time
      
if decision in ["ENVOYER_ACCROCHE", "REPONDRE"]:
                time.sleep(2)  
                driver.switch_to.active_element.send_keys(message_test)
                time.sleep(2)
                bot_dm.tap_coordonnees(632, 924)
                print("")
if __name__ == "__main__":
    lancer_test()