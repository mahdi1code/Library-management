# 📚 Library Management API

این یک پروژه ساده مدیریت کتابخانه است که با **Django** و **Django REST Framework** ساخته شده است.
هدف پروژه ارائه یک API برای مدیریت کتاب‌ها، اعضا و عملیات امانت گرفتن/برگرداندن کتاب است.

---

## 🚀 امکانات

* مدیریت کتاب‌ها (CRUD کامل: ایجاد، مشاهده، ویرایش، حذف)
* مدیریت اعضا (CRUD کامل: ایجاد، مشاهده، ویرایش، حذف)
* امانت گرفتن کتاب:

  * `POST /api/books/{id}/borrow?member={member_id}`
* بازگرداندن کتاب:

  * `POST /api/books/{id}/return?member={member_id}`
* اعتبارسنجی:

  * یک عضو نمی‌تواند بیش از **۳ کتاب** همزمان امانت داشته باشد.
  * کتابی که در امانت است دوباره قابل امانت دادن نیست.

---

## 🛠️ تکنولوژی‌ها

* Python 3.x
* Django 5.x
* Django REST Framework
* SQLite (برای توسعه)

---

## 📂 ساختار پروژه

```
Library/
│
├── core/                # اپلیکیشن اصلی شامل مدل‌ها و ویوها
│   ├── models.py        # مدل‌های Book, Member, BorrowingRecord
│   ├── serializers.py   # سریالایزرها
│   ├── views.py         # ویوست‌ها و اکشن‌ها
│   └── urls.py
│
├── Library/             # تنظیمات پروژه (settings, urls, wsgi)
│
└── manage.py
```

---

## ⚙️ نصب و اجرا

1. کلون کردن ریپوزیتوری:

   ```bash
   git clone https://github.com/mahdi1code/library-api.git
   cd library-api
   ```

2. ساخت محیط مجازی و نصب وابستگی‌ها:

   ```bash
   python -m venv venv
   source venv/bin/activate   # روی لینوکس یا مک
   venv\Scripts\activate      # روی ویندوز

   pip install -r requirements.txt
   ```

3. اجرای مایگریشن‌ها:

   ```bash
   python manage.py migrate
   ```

4. اجرای سرور:

   ```bash
   python manage.py runserver
   ```

---

## 🔗 Endpointهای اصلی

* `GET /api/books/` → لیست کتاب‌ها
* `POST /api/books/` → افزودن کتاب
* `POST /api/books/{id}/borrow?member={id}` → امانت گرفتن کتاب
* `POST /api/books/{id}/return?member={id}` → بازگرداندن کتاب

---

## 🧑‍💻 توسعه‌دهنده

* مهدی حسینی (@mahdi1code)
* برنامه‌نویس بک‌اند (Python & Django)
