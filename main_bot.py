import sys
import os
import time
import base64


from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Marqueur unique de Reddington
MARQUEUR_UNIQUE = "⟡"
UDID = "13239454B6010854"


# ──────────────────────────────────────────────
# 🔧 HELPERS ROBUSTES
# ──────────────────────────────────────────────

def creer_driver():
    
    driver = get_android_driver(
        device_name="MonTelephone",
        udid=UDID,
        extra_caps={
            "uiautomator2ServerLaunchTimeout": 60000,
            "uiautomator2ServerInstallTimeout": 60000,
            "adbExecTimeout": 60000,
            "newCommandTimeout": 300,
        }
    )
    return driver


def (screenshot_path, nom_prospect):
    try:
        if not os.path.exists(screenshot_path):
         return "ATTENDRE"

        with open(screenshot_path, "rb") as image_file:
            base64_image = base64.b64encode(image_file.read()).decode('utf-8')

        system_prompt = (
            
            f"Ton sceau secret est '{MARQUEUR_UNIQUE}'. Chacun de tes messages se termine par ce symbole.\n\n"
            f"MISSION : Regarde UNIQUEMENT le tout dernier message visible en bas de la conversation.\n\n"
            f"CAS 1 — La conversation est VIDE (aucun message) :\n"
            f"  → Initie la conversation avec une phrase d'accroche originale et humaine. "
            f"Termine OBLIGATOIREMENT par '{MARQUEUR_UNIQUE}'.\n\n"
            f"CAS 2 — Le dernier message se termine par '{MARQUEUR_UNIQUE}' :\n"
            f"  → C'est nous qui avons parlé en dernier. Réponds UNIQUEMENT le mot : ATTENDRE\n\n"
            f"CAS 3 — Le dernier message NE contient PAS '{MARQUEUR_UNIQUE}' :\n"
            f"  → Le prospect a répondu. Génère une réponse courte (max 2 phrases), "
            f"naturelle et dans la logique de la conversation. "
            f"Termine OBLIGATOIREMENT par '{MARQUEUR_UNIQUE}'.\n\n"
            f"RÈGLE ABSOLUE : Tu ne réponds JAMAIS autre chose que 'ATTENDRE' pour le CAS 2. "
            f"Pour les CAS 1 et 3, tu ne dis JAMAIS 'ATTENDRE'."
        )

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": "Analyse le dernier message et applique ta mission."},
                        {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{base64_image}"}}
                    ]
                }
            ],
            temperature=1,
            max_tokens=700
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"❌ Erreur API OpenAI : {e}")
        return "ATTENDRE"



def :
    prospect = crud.obtenir_prospect_suivant(db, id_mon_compte)
    if not prospect:
        return False, driver

    print(f"\n🎯 Cible : @{prospect.username}")


def (id_mon_compte):
    db = SessionLocal()
    nom_package = 'com.instagram.lite'

    driver = creer_driver()
    if not driver:
        print("❌ Impossible de démarrer le driver. Abandon.")
        db.close()
        return

    bot = ActionDM(driver)
    driver.quit()
    db.close()


if __name__ == "__main__":
    lancer_campagne(id_mon_compte=1)