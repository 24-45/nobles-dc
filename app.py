"""
نوبلز العقارية - موقع مستقل
Nobles Properties - Standalone Website
طبق الأصل من منصة 24-45 بدون هوية المنصة
"""

from flask import Flask, render_template, jsonify, send_from_directory, request, session, redirect, url_for
from pathlib import Path
from functools import wraps
import json

app = Flask(__name__)
app.secret_key = 'nobles-standalone-secret-key-2024'

# كلمة المرور للدخول
ACCESS_PASSWORD = '12300'

# المسارات
BASE_PATH = Path(__file__).parent
DATA_FILE = BASE_PATH / 'projects.json'


def login_required(f):
    """ديكوريتور للتحقق من تسجيل الدخول"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('logged_in'):
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


def load_data():
    """تحميل بيانات المشاريع"""
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"خطأ في تحميل البيانات: {e}")
        return {"company": {}, "projects": []}


def get_project_by_slug(slug):
    """الحصول على مشروع بواسطة الـ slug"""
    data = load_data()
    for project in data.get('projects', []):
        if project.get('slug') == slug:
            return project
    return None


def get_tenant_by_slug(slug):
    """للتوافق مع القوالب الأصلية"""
    data = load_data()
    return {
        'name': data.get('company', {}).get('name', 'نوبلز العقارية'),
        'slug': 'nobles'
    }


# ==================== صفحة تسجيل الدخول ====================

@app.route('/login', methods=['GET', 'POST'])
def login():
    """صفحة تسجيل الدخول"""
    error = None
    if request.method == 'POST':
        password = request.form.get('password', '')
        if password == ACCESS_PASSWORD:
            session['logged_in'] = True
            return redirect(url_for('home'))
        else:
            error = 'كلمة المرور غير صحيحة'
    
    return '''
    <!DOCTYPE html>
    <html dir="rtl" lang="ar">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>تسجيل الدخول - نوبلز العقارية</title>
        <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&display=swap" rel="stylesheet">
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: 'Cairo', sans-serif;
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
            }
            .login-container {
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 20px;
                padding: 50px 40px;
                width: 100%;
                max-width: 400px;
                text-align: center;
                box-shadow: 0 25px 50px rgba(0, 0, 0, 0.3);
            }
            .logo {
                width: 120px;
                height: 120px;
                margin: 0 auto 30px;
                background: linear-gradient(135deg, #C4A35A, #d4b86a);
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 48px;
                color: #1a1a2e;
                font-weight: 700;
            }
            h1 {
                color: #fff;
                font-size: 1.8rem;
                margin-bottom: 10px;
            }
            .subtitle {
                color: #C4A35A;
                font-size: 1rem;
                margin-bottom: 30px;
            }
            .form-group {
                margin-bottom: 20px;
            }
            input[type="password"] {
                width: 100%;
                padding: 15px 20px;
                border: 2px solid rgba(196, 163, 90, 0.3);
                border-radius: 10px;
                background: rgba(255, 255, 255, 0.05);
                color: #fff;
                font-size: 1.1rem;
                font-family: 'Cairo', sans-serif;
                text-align: center;
                letter-spacing: 8px;
                transition: all 0.3s;
            }
            input[type="password"]:focus {
                outline: none;
                border-color: #C4A35A;
                box-shadow: 0 0 20px rgba(196, 163, 90, 0.2);
            }
            input[type="password"]::placeholder {
                letter-spacing: normal;
                color: #888;
            }
            button {
                width: 100%;
                padding: 15px;
                background: linear-gradient(135deg, #C4A35A, #d4b86a);
                border: none;
                border-radius: 10px;
                color: #1a1a2e;
                font-size: 1.1rem;
                font-weight: 700;
                font-family: 'Cairo', sans-serif;
                cursor: pointer;
                transition: all 0.3s;
            }
            button:hover {
                transform: translateY(-2px);
                box-shadow: 0 10px 30px rgba(196, 163, 90, 0.3);
            }
            .error {
                background: rgba(220, 53, 69, 0.2);
                border: 1px solid rgba(220, 53, 69, 0.5);
                color: #ff6b6b;
                padding: 12px;
                border-radius: 8px;
                margin-bottom: 20px;
                font-size: 0.95rem;
            }
            .footer-text {
                margin-top: 30px;
                color: #666;
                font-size: 0.85rem;
            }
        </style>
    </head>
    <body>
        <div class="login-container">
            <div class="logo">N</div>
            <h1>نوبلز العقارية</h1>
            <p class="subtitle">Nobles Properties</p>
            ''' + (f'<div class="error">{error}</div>' if error else '') + '''
            <form method="POST">
                <div class="form-group">
                    <input type="password" name="password" placeholder="أدخل كلمة المرور" required autofocus>
                </div>
                <button type="submit">دخول</button>
            </form>
            <p class="footer-text">© 2026 نوبلز العقارية - جميع الحقوق محفوظة</p>
        </div>
    </body>
    </html>
    ''', 200 if not error else 401


@app.route('/logout')
def logout():
    """تسجيل الخروج"""
    session.pop('logged_in', None)
    return redirect(url_for('login'))


# ==================== الصفحات الرئيسية ====================

@app.route('/')
@login_required
def home():
    """الصفحة الرئيسية"""
    data = load_data()
    tenant = get_tenant_by_slug('nobles')
    # ترتيب المشاريع حسب order
    projects = sorted(data.get('projects', []), key=lambda x: x.get('order', 999))
    return render_template('index.html', 
                         tenant=tenant,
                         config=data,
                         company=data.get('company', {}),
                         projects=projects)


@app.route('/projects')
@login_required
def projects():
    """صفحة المشاريع"""
    data = load_data()
    tenant = get_tenant_by_slug('nobles')
    # ترتيب المشاريع حسب order
    projects_list = sorted(data.get('projects', []), key=lambda x: x.get('order', 999))
    return render_template('projects.html', 
                         tenant=tenant,
                         config=data,
                         company=data.get('company', {}),
                         projects=projects_list)


@app.route('/project/<slug>')
@login_required
def project_detail(slug):
    """صفحة تفاصيل المشروع"""
    data = load_data()
    project = get_project_by_slug(slug)
    if not project:
        return render_template('404.html'), 404
    tenant = get_tenant_by_slug('nobles')
    return render_template('project_detail.html', 
                         tenant=tenant,
                         company=data.get('company', {}),
                         project=project)


@app.route('/about')
@login_required
def about():
    """صفحة عن الشركة"""
    data = load_data()
    tenant = get_tenant_by_slug('nobles')
    return render_template('about.html', 
                         tenant=tenant,
                         config=data,
                         company=data.get('company', {}),
                         projects=data.get('projects', []))


@app.route('/contact')
@login_required
def contact():
    """صفحة التواصل"""
    data = load_data()
    return render_template('contact.html', 
                         company=data.get('company', {}))


# ==================== تقارير المشاريع الكاملة (طبق الأصل) ====================

@app.route('/alic')
@app.route('/alic-report')
@login_required
def alic_report():
    """تقرير مشروع مدينة عمان اللوجستية والصناعية - طبق الأصل"""
    data = load_data()
    project = get_project_by_slug('alic-almuwaqqar')
    tenant = get_tenant_by_slug('nobles')
    return render_template('project_report_alic.html',
                         tenant=tenant,
                         project=project,
                         config=data)


@app.route('/motor-city')
@app.route('/motor-city-report')
@login_required
def motor_city_report():
    """تقرير مشروع مدينة السيارات - طبق الأصل"""
    data = load_data()
    project = get_project_by_slug('automotive-city')
    tenant = get_tenant_by_slug('nobles')
    return render_template('project_report_motor_city.html',
                         tenant=tenant,
                         project=project,
                         config=data)


# ==================== روابط التوافق مع المنصة الأصلية ====================

@app.route('/tenant/nobles')
@app.route('/nobles')
def tenant_home():
    """للتوافق مع الروابط القديمة"""
    return home()


@app.route('/tenant/nobles/projects')
def tenant_projects():
    """للتوافق مع الروابط القديمة"""
    return projects()


@app.route('/tenant/nobles/about')
def tenant_about():
    """للتوافق مع الروابط القديمة"""
    return about()


@app.route('/tenant/nobles/project/<slug>/report')
def tenant_project_report(slug):
    """للتوافق مع الروابط القديمة"""
    if slug == 'alic-almuwaqqar':
        return alic_report()
    elif slug == 'automotive-city':
        return motor_city_report()
    return project_detail(slug)


# ==================== API ====================

@app.route('/api/projects')
def api_projects():
    """API للمشاريع"""
    data = load_data()
    return jsonify(data.get('projects', []))


@app.route('/api/project/<slug>')
def api_project(slug):
    """API لمشروع محدد"""
    project = get_project_by_slug(slug)
    if not project:
        return jsonify({"error": "المشروع غير موجود"}), 404
    return jsonify(project)


# ==================== الملفات الثابتة ====================

@app.route('/favicon.ico')
def favicon():
    return send_from_directory(app.static_folder + '/images', 
                              'favicon.svg', 
                              mimetype='image/svg+xml')


# ==================== API Routes ====================

@app.route('/api/questionnaire/<int:id>/load')
def api_questionnaire_load(id):
    """Dummy API endpoint - returns empty data"""
    return jsonify({'success': True, 'data': {}})


@app.route('/api/<path:path>')
def api_catch_all(path):
    """Catch all API routes and return empty response"""
    return jsonify({'success': True, 'data': {}})


# ==================== صفحات الخطأ ====================

@app.errorhandler(404)
def page_not_found(e):
    # Simple 404 response without template to avoid url_for issues
    return '''
    <!DOCTYPE html>
    <html dir="rtl" lang="ar">
    <head>
        <meta charset="UTF-8">
        <title>404 - الصفحة غير موجودة</title>
        <style>
            body { font-family: 'Segoe UI', Tahoma, sans-serif; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); 
                   color: white; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
            .container { text-align: center; }
            h1 { font-size: 120px; margin: 0; color: #C4A35A; }
            p { font-size: 24px; margin: 20px 0; }
            a { color: #C4A35A; text-decoration: none; padding: 15px 40px; border: 2px solid #C4A35A; border-radius: 30px; 
                display: inline-block; transition: all 0.3s; }
            a:hover { background: #C4A35A; color: #1a1a2e; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>404</h1>
            <p>عذراً، الصفحة التي تبحث عنها غير موجودة</p>
            <a href="/">العودة للرئيسية</a>
        </div>
    </body>
    </html>
    ''', 404


@app.errorhandler(500)
def internal_error(e):
    return '''
    <!DOCTYPE html>
    <html dir="rtl" lang="ar">
    <head>
        <meta charset="UTF-8">
        <title>500 - خطأ في الخادم</title>
        <style>
            body { font-family: 'Segoe UI', Tahoma, sans-serif; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); 
                   color: white; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
            .container { text-align: center; }
            h1 { font-size: 120px; margin: 0; color: #C4A35A; }
            p { font-size: 24px; margin: 20px 0; }
            a { color: #C4A35A; text-decoration: none; padding: 15px 40px; border: 2px solid #C4A35A; border-radius: 30px; 
                display: inline-block; transition: all 0.3s; }
            a:hover { background: #C4A35A; color: #1a1a2e; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>500</h1>
            <p>حدث خطأ في الخادم. يرجى المحاولة لاحقاً</p>
            <a href="/">العودة للرئيسية</a>
        </div>
    </body>
    </html>
    ''', 500


# ==================== تشغيل التطبيق ====================

if __name__ == '__main__':
    print("=" * 50)
    print("  نوبلز العقارية - Nobles Properties")
    print("  http://localhost:5002")
    print("=" * 50)
    app.run(host='0.0.0.0', port=5002, debug=True)
