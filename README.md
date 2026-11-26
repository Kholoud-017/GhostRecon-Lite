# 🔍 GhostRecon-Lite (Passive OSINT Tool)

أداة بايثون خفيفة وسريعة لجمع المعلومات الاستخباراتية مفتوحة المصدر (Passive OSINT) حول النطاقات العامة وتوليد تقارير أمنية بصيغة Markdown.

## 🚀 المميزات
- **IP Resolution:** استخراج عنوان الـ IP المرتبط بالنطاق.
- **Security Headers Inspection:** فحص الترويسات الأمنية الأساسية للسيرفر (`Server`, `HSTS`, `X-Frame-Options`).
- **Passive Subdomain Discovery:** استخراج النطاقات الفرعية المسجلة في شهادات SSL العامة عبر `crt.sh` دون إرسال طلبات مباشرة مزعجة للهدف.
- **Auto-Reporting:** تصدير النتائج تلقائياً إلى ملف `.md` جاهز للقراءة والمشاركة.

## 🛠️ طريقة التشغيل
1. تثبيت مكتبة `requests`:
   ```bash
   pip install requests

   ## 📄 نموذج التقرير (Sample Output)
يمكنك الاطلاع على نموذج حي للتقرير الذي تولده الأداة عند فحص النطاق `example.com` في الملف المرفق:
👉 [example.com_recon_report.md](./example.com_recon_report.md)