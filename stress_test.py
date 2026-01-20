import requests
import time

print("🚀 Stres testi başlıyor...!")

#YÜK OLUŞTURMA DÖNGÜSÜ
for i in range(100):
    try:
        requests.get("http://localhost:3000")
        if i % 10 == 0:
            print(f"{i} istek gönderildi...")
    except:
        pass
    time.sleep(0.1) 
print("✅ Test bitti. Grafana'ya bak!")