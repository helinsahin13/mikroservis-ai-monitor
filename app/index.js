const express = require('express');
const client = require('prom-client');
const app = express();

//  PROMETHEUS KAYIT MERKEZİ 
const register = new client.Registry();
client.collectDefaultMetrics({ register });

//  HATA SAYACI 
const errorCounter = new client.Counter({
  name: 'microservice_errors_total',
  help: 'Total number of errors',
  registers: [register],
});

//  UYGULAMA MANTIĞI VE YAPAY HATA OLUŞTURUCU ---
app.get('/', (req, res) => {
  if (Math.random() > 0.8) {
    errorCounter.inc(); 
    res.status(500).send('Hata oluştu!');
  } else {
    res.send('Sistem çalışıyor!');
  }
});

// PROMETHEUS METRICSTEN VERİ OKUR
app.get('/metrics', async (req, res) => {
  res.set('Content-Type', register.contentType);
  res.end(await register.metrics());
});

app.listen(3000, () => console.log('Servis 3000 portunda çalışıyor...'));