import datetime
import time

ekle = [
    ("zaman_uyu", time.sleep),
    ("zaman_olustur", time.time),
    ("zaman_olustur_ns", time.time_ns),
    ("zaman_perf", time.perf_counter),
    ("zaman_perf_ns", time.perf_counter_ns),
    ("zaman_islem", time.process_time),
    ("zaman_islem_ns", time.process_time_ns),
    ("tarih_simdi", datetime.datetime.now),
    ("tarih_simdi_utc", datetime.datetime.now(datetime.timezone.utc)),
    ("tarih_formatla", datetime.datetime.strftime),
]
