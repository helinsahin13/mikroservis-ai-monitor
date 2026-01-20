import time
import requests
import numpy as np
from prometheus_client import start_http_server, Gauge

# AYARLAR VE BAĞLANTILAR 
PROMETHEUS_URL = "http://prometheus:9090/api/v1/query"
QUERY = "microservice_errors_total" 

AI_ANOMALY_GAUGE = Gauge('ai_anomaly_score', 'AI Anomali Skoru')

#  VERİ TOPLAMA FONKSİYONU
def fetch_metrics():
    try:
        response = requests.get(PROMETHEUS_URL, params={'query': QUERY}, timeout=5)
        data = response.json()
        if data['status'] == 'success' and data['data']['result']:
            return float(data['data']['result'][0]['value'][1])
    except:
        return 0
    return 0

# ANALİZ VE ANOMALİ TESPİT MEKANİZMASI 
def analyze():
    history = []
    print("AI Modülü verileri analiz ediyor...")
    while True:
        val = fetch_metrics()
        history.append(val)
        
        # İSTATİSTİKSEL HESAPLAMA 
        if len(history) > 5: 
            history.pop(0)
            mean = np.mean(history)
            std = np.std(history)
            
            # --- 5. Z-SCORE İLE KARAR VERME ---
            if std > 0:
                z_score = abs(val - mean) / std
                AI_ANOMALY_GAUGE.set(z_score)
            else:
                AI_ANOMALY_GAUGE.set(0)
        
        time.sleep(5)

if __name__ == "__main__":
    start_http_server(5000)
    analyze()