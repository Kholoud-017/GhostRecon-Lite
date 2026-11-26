import socket
import requests
from datetime import datetime

def get_ip(domain):
    try:
        return socket.gethostbyname(domain)
    except socket.gaierror:
        return "تعذر العثور على IP"

def get_headers(domain):
    try:
        response = requests.get(f"https://{domain}", timeout=5)
        interesting_headers = ["Server", "X-Powered-By", "Strict-Transport-Security", "X-Frame-Options"]
        found = {h: response.headers.get(h, "غير موجود (قد يمثل نقطة ضعف)") for h in interesting_headers}
        return response.status_code, found
    except requests.RequestException as e:
        return None, {"Error": str(e)}

def get_subdomains(domain):
    url = f"https://crt.sh/?q=%25.{domain}&output=json"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            subdomains = set()
            for entry in data:
                name = entry.get("name_value", "")
                for sub in name.split("\n"):
                    if "*" not in sub:
                        subdomains.add(sub.strip().lower())
            return sorted(list(subdomains))[:15] # أول 15 نطاق فرعي لتجنب الإطالة
        return []
    except Exception:
        return []

def run_recon(target):
    print(f"\n[*] جاري جمع المعلومات السلبية (Passive OSINT) للهدف: {target}...\n")
    
    ip = get_ip(target)
    status, headers = get_headers(target)
    subdomains = get_subdomains(target)

    report = []
    report.append(f"# تقرير الاستطلاع السلبي (OSINT Report) - {target}")
    report.append(f"- **التاريخ:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append(f"- **عنوان IP:** `{ip}`")
    report.append(f"- **حالة الموقع (Status Code):** `{status}`\n")

    report.append("## 1. ترويسات السيرفر والأمان (Security Headers)")
    for key, val in headers.items():
        report.append(f"- **{key}:** `{val}`")

    report.append("\n## 2. النطاقات الفرعية المكتشفة (Subdomains via crt.sh)")
    if subdomains:
        for sub in subdomains:
            report.append(f"- {sub}")
    else:
        report.append("- لم يتم العثور على نطاقات فرعية عامة.")

    final_output = "\n".join(report)
    print(final_output)

    filename = f"{target}_recon_report.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(final_output)
    print(f"\n[+] تم حفظ التقرير بنجاح في الملف: {filename}")

if __name__ == "__main__":
    target_domain = input("أدخل اسم النطاق (مثال: example.com): ").strip()
    if target_domain:
        run_recon(target_domain)