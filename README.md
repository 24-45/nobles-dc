# نوبلز العقارية - Nobles Properties
موقع مستقل لشركة نوبلز العقارية

## المتطلبات
- Python 3.9+
- Flask

## التثبيت المحلي

```bash
# إنشاء بيئة افتراضية
python3 -m venv venv

# تفعيل البيئة
source venv/bin/activate  # Linux/Mac
# أو
venv\Scripts\activate  # Windows

# تثبيت المتطلبات
pip install -r requirements.txt

# تشغيل التطبيق
python app.py
```

الموقع سيعمل على: http://localhost:5002

## النشر على الهوستنج

### خيار 1: Railway / Render / Heroku

1. ارفع الملفات على GitHub
2. اربط المستودع بالخدمة
3. سيتم النشر تلقائياً

### خيار 2: VPS (مثل DigitalOcean, Linode)

```bash
# تثبيت المتطلبات
pip install -r requirements.txt

# تشغيل بـ Gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### خيار 3: cPanel / Shared Hosting

استخدم ملف `.htaccess` و `passenger_wsgi.py` المرفقين

## هيكل الملفات

```
nobles-standalone/
├── app.py                 # التطبيق الرئيسي
├── requirements.txt       # المتطلبات
├── projects.json          # بيانات المشاريع
├── Procfile              # للنشر على Heroku/Railway
├── templates/            # القوالب
│   ├── base.html
│   ├── index.html
│   ├── projects.html
│   ├── project_detail.html
│   ├── about.html
│   ├── contact.html
│   ├── 404.html
│   └── 500.html
└── static/               # الملفات الثابتة
    ├── css/
    ├── js/
    └── images/
```

## تخصيص الموقع

- تعديل بيانات الشركة: `projects.json`
- تعديل التصميم: `templates/base.html`
- الألوان الرئيسية: `--nobles-gold: #C4A35A`

## الدعم

للاستفسارات: info@noblesproperties.com
