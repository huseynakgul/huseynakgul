# blog_post_generator/ai_service.py

import openai
from .config import OPENAI_API_KEY

# OpenAI API anahtarını ayarla
# Gerçek uygulamalarda bu anahtarın güvenli bir şekilde yönetildiğinden emin olun
if not OPENAI_API_KEY or OPENAI_API_KEY == "BURAYA_KENDI_OPENAI_API_ANAHTARINIZI_GIRIN":
    raise ValueError("OpenAI API anahtarı 'config.py' dosyasında ayarlanmamış. Lütfen anahtarınızı ekleyin.")

openai.api_key = OPENAI_API_KEY

def generate_blog_post(topic: str) -> str:
    """
    Verilen bir konu başlığına göre OpenAI API'sini kullanarak bir blog yazısı taslağı oluşturur.

    Args:
        topic (str): Blog yazısının konusu.

    Returns:
        str: Oluşturulan blog yazısı taslağı veya bir hata mesajı.
    """
    try:
        # GPT-3.5-turbo veya daha yeni bir model kullanmak genellikle daha iyi sonuçlar verir.
        # ChatCompletion endpoint'ini kullanmak, eski Completion'a göre daha esnek ve güçlüdür.
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "Sen, verilen konularda bilgilendirici ve ilgi çekici blog yazıları yazan bir AI asistanısın."
                },
                {
                    "role": "user",
                    "content": f"Lütfen '{topic}' konusunda bir blog yazısı taslağı oluştur. Yazı, bir giriş, birkaç ana başlık ve bir sonuç içermelidir."
                }
            ],
            temperature=0.7,  # Yaratıcılık seviyesi (0.0 - 2.0)
            max_tokens=1000,  # Maksimum çıktı uzunluğu
            top_p=1.0,
            frequency_penalty=0.0,
            presence_penalty=0.0
        )

        # API'den gelen yanıtın içinden metni ayıkla
        if response.choices:
            return response.choices[0].message['content'].strip()
        else:
            return "Yapay zekadan geçerli bir yanıt alınamadı."

    except openai.error.AuthenticationError as e:
        # API anahtarı geçersiz olduğunda bu hata oluşur
        print(f"Hata: OpenAI API anahtarı geçersiz veya süresi dolmuş. Lütfen 'config.py' dosyasını kontrol edin.")
        return ""
    except Exception as e:
        # Diğer olası hatalar (örn: ağ bağlantısı)
        print(f"Beklenmedik bir hata oluştu: {e}")
        return ""
