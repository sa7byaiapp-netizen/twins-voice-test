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

## النشر من GitHub

1. أنشئ Hugging Face access token بصلاحية **Write** من إعدادات حسابك. لا ترسله في المحادثة.
2. في GitHub افتح Settings → Secrets and variables → Actions، ثم أنشئ Repository secret اسمه `HF_TOKEN` والصق الرمز.
3. افتح Actions وشغّل workflow باسم **Publish Shaker voice service to Hugging Face**.
4. سينشئ الـ workflow مساحة خاصة باسم `Ebrahim911/shaker-egyptian-voice` ويرفع ملفات الخدمة.
5. من إعدادات الـ Space اختر Hardware: **ZeroGPU** إذا كان متاحًا لحسابك.
6. من Space Settings → Variables and secrets أضف `HF_TOKEN` أيضًا إذا كان مستودع Masry-Speech يطلب موافقة وصول.

## API

تُتاح دالة Gradio باسم `/generate` عبر Gradio Client بعد تشغيل الـ Space. استخدم رابط الـ Space وبيانات الدخول المناسبة عند ربط التطبيق لاحقًا.

## حدود النسخة التجريبية

ZeroGPU المجاني له حصة استخدام يومية وطابور انتظار، لذلك هذه النسخة للاختبار وإثبات الربط فقط وليست ضمانًا لخدمة إنتاجية تعمل بلا انقطاع.

لا يحتوي هذا المستودع على كود تطبيق شاكر أو أسراره.
