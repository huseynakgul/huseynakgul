# blog_post_generator/main.py

# ai_service modülündeki ana fonksiyonu içeri aktar
# Göreceli içe aktarma (relative import) kullanarak aynı paket içindeki modüle ulaşıyoruz.
from .ai_service import generate_blog_post

def main():
    """
    Ana uygulama fonksiyonu. Kullanıcıdan bir konu alır,
    AI servisini kullanarak blog yazısı oluşturur ve sonucu ekrana basar.
    """
    print("--- AI Destekli Blog Yazısı Oluşturucu ---")
    print("Uygulamadan çıkmak için 'çıkış' yazabilirsiniz.")

    while True:
        # Kullanıcıdan bir blog konusu girmesini iste
        topic = input("\nLütfen bir blog konusu girin: ")

        if topic.lower() == 'çıkış':
            print("Uygulamadan çıkılıyor. Hoşça kalın!")
            break

        if not topic:
            print("Lütfen geçerli bir konu girin.")
            continue

        print(f"\n'{topic}' konusunda blog yazısı oluşturuluyor... Lütfen bekleyin.")

        # AI servisini çağırarak blog yazısını oluştur
        try:
            blog_post = generate_blog_post(topic)

            # Sonucu ekrana yazdır
            if blog_post:
                print("\n--- Oluşturulan Blog Yazısı Taslağı ---")
                print(blog_post)
                print("-----------------------------------------")
            else:
                # generate_blog_post içinde bir hata oluştuğunda boş dönebilir.
                # Hata mesajı zaten ai_service içinde yazdırıldığı için burada ek bir şeye gerek yok.
                print("\nBlog yazısı oluşturulamadı. Lütfen terminaldeki hata mesajlarını kontrol edin.")

        except Exception as e:
            # Beklenmedik başka bir hata olursa yakala
            print(f"Ana uygulamada beklenmedik bir hata oluştu: {e}")


# Bu betik doğrudan çalıştırıldığında main() fonksiyonunu çağır
if __name__ == "__main__":
    main()
