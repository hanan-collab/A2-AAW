# Tugas A2: Workload Design
Nama: Hanan Adipratama

NPM: 2206081824

## 1. Kode Implementasi

### `producer.py`
Kode ini bertugas sebagai **Producer** yang mengirimkan event ke dalam queue RabbitMQ bernama `tugas_queue`.

```python
import pika
import time

# Mengatur kredensial untuk login ke RabbitMQ
credentials = pika.PlainCredentials('admin', 'admin')
connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost', credentials=credentials))
channel = connection.channel()

# Mendeklarasikan queue bernama 'tugas_queue'
channel.queue_declare(queue='tugas_queue')

# Mengirimkan 5 event berturut-turut dengan jeda 1 detik
for i in range(1, 6):
    message = f"Event Message #{i}"
    channel.basic_publish(exchange='', routing_key='tugas_queue', body=message)
    print(f" [x] Sent '{message}'")
    time.sleep(1)

connection.close()
```
Producer melakukan koneksi ke server RabbitMQ secara lokal, mendeklarasikan `tugas_queue`, dan mempublikasikan 5 buah pesan secara berurutan dengan jeda 1 detik di setiap pengirimannya, setelah itu koneksi ditutup.

### `consumer.py`
Kode ini bertugas sebagai Consumer yang secara terus-menerus mendengarkan dan memproses pesan dari `tugas_queue`.

```python
import pika

credentials = pika.PlainCredentials('admin', 'admin')
connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost', credentials=credentials))
channel = connection.channel()

channel.queue_declare(queue='tugas_queue')

def callback(ch, method, properties, body):
    print(f" [x] Received and processed: {body.decode()}")

channel.basic_consume(queue='tugas_queue', on_message_callback=callback, auto_ack=True)

print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()
```
Consumer melakukan koneksi ke broker dan queue yang sama. Ketika pesan baru masuk ke queue tersebut, Consumer secara otomatis mengambilnya dan memanggil fungsi `callback()` untuk memproses/mencetak isi pesannya.

---

## 2. Demonstrasi
Berikut adalah demonstrasi pengiriman dan pemrosesan event secara *real-time*:

![Demonstrasi Eksekusi RabbitMQ](image.png)

Terlihat bahwa saat `producer.py` dijalankan di satu sisi terminal dan mencetak log pengiriman `Event Message #1` hingga `#5`, `consumer.py` yang berjalan di sisi terminal lain langsung menangkap pesan tersebut pada detik yang sama (*real-time*). 

---

## 3. Penjelasan Mekanisme & Evaluasi Pengujian

**A. Bagaimana event dikirim, disimpan, dan diproses secara real-time?**
- **Dikirim:** Event, yang mana pada contoh ini berupa teks string, dikirim oleh Producer ke Message Broker (RabbitMQ) tanpa perlu mengetahui siapa atau di mana Consumer berada.
- **Disimpan:** RabbitMQ menerima pesan tersebut dan menyimpannya ke dalam struktur data *queue* (queue bernama `tugas_queue`). Jika Consumer belum aktif atau sedang sibuk, RabbitMQ akan menyimpan pesan-pesan tersebut dengan aman di dalam queue.
- **Diproses secara real time:** Karena Consumer sedang melakukan listening pada queue tersebut, RabbitMQ langsung meneruskan event tersebut ke Consumer seketika setelah masuk queue. Oleh sebab itu, hasil log langsung dicetak di terminal Consumer pada waktu yang bersamaan.

**B. Bagaimana mekanisme komunikasi *Asynchronous* bekerja dan perbedaannya dengan *Request-Response* biasa?**
- **Komunikasi Asynchronous (Event-Driven):** Model komunikasinya bersifat *fire and forget*. Producer hanya perlu mengirim event ke broker lalu dapat langsung melanjutkan pekerjaannya tanpa perlu menunggu respon atau konfirmasi apa pun dari Consumer.
- **Perbedaan dengan Request-Response (Synchronous):** 
  - **Waiting Time:** Pada mekanisme *Request-Response* biasa, client harus menunggu balasan dari server sebelum bisa melanjutkan kode/tugas selanjutnya. Pada *Asynchronous*, waktu tunggu ini dihilangkan sehingga aplikasi lebih cepat (tidak terjadi *bottleneck*).
  - **Coupling:** *Request-Response* mensyaratkan client dan server aktif di saat yang bersamaan. Jika penerima mati/offline, komunikasi akan gagal. Pada mekanisme *Asynchronous* menggunakan *message broker*, loosely coupled. Jika Consumer mati, Producer tetap bisa beroperasi dan mengirim pesan, di mana pesan tersebut akan ditampung dengan aman di dalam *broker* hingga Consumer hidup kembali.

---

## Penggunaan Generative AI
AI Assistant digunakan untuk membantu menyusun struktur dasar kode Python berdasarkan referensi tutorial modul dan penyusunan penjelasan konsep teoritis pada README.
