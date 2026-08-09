import time
from datetime import datetime

# إعدادات البوت المقترنة بحسابك
TELEGRAM_TOKEN = "7957584411:AAGnEjGWfQ2MyWvleyAuvBbc-2qhc41KdKw"
CHAT_ID = "530923271"

def check_and_send_signals():
    # 1. تحديث جلب البيانات الحية (تأكد من استدعاء دالة تحديث live_df الخاصة بك هنا)
    # live_df = fetch_latest_data() 
    
    last_candle = live_df.iloc[-1]
    rr = 2.0

    signal_type = None
    if last_candle.get("signal") == 1:
        signal_type = "🟢 BUY / LONG"
        entry_price = last_candle["close"]
        sl_price = last_candle.get("zLow", entry_price * 0.995)
        risk = entry_price - sl_price
        tp_price = entry_price + (risk * rr)

    elif last_candle.get("signal") == -1:
        signal_type = "🔴 SELL / SHORT"
        entry_price = last_candle["close"]
        sl_price = last_candle.get("zHigh", entry_price * 1.005)
        risk = sl_price - entry_price
        tp_price = entry_price - (risk * rr)

    # 2. إرسال التنبيه فقط في حال وجود إشارة حقيقية
    if signal_type:
        msg = f"""
⚡ **إشارة تداول جديدة - GOLD (XAUUSD)** ⚡

*النوع:* {signal_type}
*سعر الدخول:* `{entry_price:.2f}`
*وقف الخسارة (SL):* `{sl_price:.2f}`
*أخذ الأرباح (TP):* `{tp_price:.2f}`
*توقيت بغداد:* {last_candle['baghdad_time'].strftime('%Y-%m-%d %H:%M')}
"""
        send_telegram_alert(msg)
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ تم إرسال إشارة {signal_type}")
    else:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ⏳ لا توجد إشارة، تم فحص الشمعة الأخيرة بنجاح.")

# تشغيل المتابعة المستمرة كل 15 دقيقة (900 ثانية)
print("🚀 بدأ نظام المتابعة الفورية للذهب...")
while True:
    try:
        check_and_send_signals()
    except Exception as e:
        print(f"❌ حدث خطأ أثناء الفحص: {e}")
    
    # الانتظار لمدة 15 دقيقة قبل إعادة الفحص
    time.sleep(900)
