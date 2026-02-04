# AI Destekli Blog Yazısı Oluşturucu

Bu proje, OpenAI API'sini kullanarak belirli bir konuda blog yazısı taslakları oluşturan basit bir Python komut satırı aracıdır.

## Kurulum

1.  **Projeyi klonlayın veya indirin:**
    ```bash
    git clone <proje-repo-adresi>
    cd <proje-dizini>
    ```

2.  **Gerekli kütüphaneleri yükleyin:**
    Proje bir `requirements.txt` dosyası içerir. Aşağıdaki komutla gerekli kütüphaneyi (openai) kurabilirsiniz:
    ```bash
    pip install -r requirements.txt
    ```

## Yapılandırma

Projeyi çalıştırmadan önce OpenAI API anahtarınızı yapılandırmanız gerekmektedir.

1.  `blog_post_generator/config.py` dosyasını bir metin düzenleyici ile açın.

2.  Dosyanın içindeki `OPENAI_API_KEY` değişkeninin değerini kendi OpenAI API anahtarınızla değiştirin.
    ```python
    # Örnek:
    OPENAI_API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
    ```

## Çalıştırma

Yapılandırmayı tamamladıktan sonra, aşağıdaki komutla uygulamayı çalıştırabilirsiniz:

```bash
python blog_post_generator/main.py
```

Uygulama sizden bir blog konusu girmenizi isteyecektir. Konuyu girdikten sonra, yapay zeka tarafından oluşturulan blog yazısı taslağı ekrana yazdırılacaktır.
