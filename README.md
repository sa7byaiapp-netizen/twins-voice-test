---
title: Shaker Egyptian Voice
emoji: 🎙️
colorFrom: purple
colorTo: pink
sdk: gradio
app_file: app.py
pinned: false
hf_oauth: true
---

# شاكر — الصوت المصري

خدمة تجريبية مستقلة لتوليد كلام باللهجة المصرية باستخدام:
- `MLOpsMENA/Masry-Speech`
- `OpenBMB/VoxCPM2`

## التشغيل

1. أنشئ Hugging Face Space جديدًا واختر SDK: Gradio.
2. اختر Hardware: ZeroGPU إذا كان متاحًا لحسابك.
3. ارفع ملفات هذا المستودع إلى الـ Space أو اربطه بهذا الفرع.
4. إذا طلب مستودع Masry-Speech موافقة وصول، أضف سرًا باسم `HF_TOKEN` من Settings → Variables and secrets. لا تضع الرمز في الكود.
5. انتظر اكتمال بناء الـ Space ثم جرّب جملة قصيرة.

## API

تُتاح دالة Gradio باسم `/generate` عبر Gradio Client بعد تشغيل الـ Space. استخدم رابط الـ Space وبيانات الدخول المناسبة عند ربط التطبيق لاحقًا.

## حدود النسخة التجريبية

ZeroGPU المجاني له حصة استخدام يومية وطابور انتظار، لذلك هذه النسخة للاختبار وإثبات الربط فقط وليست ضمانًا لخدمة إنتاجية تعمل بلا انقطاع.

لا يحتوي هذا المستودع على كود تطبيق شاكر أو أسراره.
