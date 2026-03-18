import uuid
from datetime import date, timedelta
from pathlib import Path
from typing import Optional

import pandas as pd
import streamlit as st


# ---------- Configuration ----------
APP_TITLE = "Lycée Al-Jahid Library Inventory & Circulation"
APP_TITLE_AR = "نظام مكتبة Lycée Al-Jahid - الجرد والإعارة"

LANG_EN = "en"
LANG_AR = "ar"

STATUS_AVAILABLE_EN = "Available"
STATUS_BORROWED_EN = "Borrowed"
STATUS_AVAILABLE_AR = "متاح"
STATUS_BORROWED_AR = "مُعار"

DEFAULT_LANG = LANG_AR

BOOKS_CSV = Path("books_inventory.csv")
LOANS_CSV = Path("circulation_ledger.csv")

BOOK_COLUMNS = [
    "Book_UID",
    "Numerical_ID",
    "Special_Code",
    "Title",
    "Category",
    "Owner",
    "Current_Status",
]

LOAN_COLUMNS = [
    "Student_Name",
    "Class_Section",
    "Academic_Level",
    "Ordinal_Number",
    "Linked_Book",
    "Loan_Date",
    "Target_Return_Date",
    # Extra technical column for better tracking (not exposed in spec UI)
    "Returned_Date",
]

TRANSLATIONS = {
    LANG_EN: {
        "nav_title": "Navigation",
        "nav_go_to": "Go to",
        "language": "Language",
        "dashboard": "Dashboard",
        "register_book": "Register New Book",
        "checkout_book": "Check-out Book",
        "checkin_book": "Check-in Book",
        "search_reports": "Search & Reports",
        "app_summary": "Track books, lending, and overdue returns from a single workspace.",
        "overdue_alerts": "**Overdue Alerts:** {n} student(s) have overdue books.",
        "overdue_alerts_none": "**Overdue Alerts:** None.",
        "inventory_overview": "Inventory Overview",
        "master_inventory": "Master Book Inventory",
        "no_books_registered": "No books have been registered yet.",
        "overdue_loans": "Overdue Loans",
        "no_overdue": "No overdue loans. All good!",
        "overdue_loans_count": "There are {n} overdue loan(s).",
        "register_new_book": "Register New Book",
        "num_id_label": "Numerical ID (Physical Index Number)",
        "special_code_label": "Special Code / Barcode",
        "title_label": "Title",
        "category_label": "Category (e.g., Philosophy, Science)",
        "owner_label": "Owner / Donor",
        "add_book_btn": "Add Book to Inventory",
        "checkout_title": "Check-out Book to Student",
        "no_available_books": "No books are currently available for borrowing.",
        "student_information": "Student Information",
        "student_name_label": "Student Name (Full Legal Name)",
        "class_section_label": "Class / Section (e.g., STE, Science)",
        "academic_level_label": "Academic Level (e.g., 1st Year, Baccalaureate)",
        "ordinal_number_label": "Ordinal Number in Class Registry",
        "select_book_label": "Select Book to Borrow",
        "loan_date_label": "Loan Date",
        "target_return_label": "Target Return Date (Deadline)",
        "target_return_help": "Student should return the book by this date.",
        "confirm_checkout_btn": "Confirm Check-out",
        "target_return_before_loan_error": "Target Return Date cannot be before Loan Date.",
        "checkout_success": "Book successfully checked out and marked as Borrowed.",
        "checkin_title": "Check-in Book from Student",
        "no_borrowed_books": "No books are currently marked as Borrowed.",
        "select_checkin_label": "Select Book to Check-in",
        "confirm_checkin_btn": "Confirm Check-in",
        "no_active_loans_for_borrowed": "No active loans are associated with borrowed books.",
        "checkin_success": "Book successfully checked in and marked as Available.",
        "search_filter_title": "Advanced Search & Filter",
        "tab_search_books": "Search Books",
        "tab_lookup_students": "Lookup Student Loans",
        "search_by_id": "Search by Numerical ID or Special Code",
        "filter_by_category": "Filter by Category",
        "filter_by_status": "Filter by Status",
        "status_any": "Any",
        "status_available": "Available",
        "status_borrowed": "Borrowed",
        "no_books_match_filters": "No books match the current filters.",
        "student_name_input": "Student Name",
        "class_section_input": "Class / Section",
        "search_loans_btn": "Search Loans",
        "no_active_loans": "No active loans found for the given criteria.",
        "inventory_metric_total": "Total Books",
        "inventory_metric_borrowed": "Borrowed",
        "inventory_metric_available": "Available",
        "inventory_metric_overdue": "Overdue",
        "master_status": "Current_Status",
        "empty_field": "Field '{label}' cannot be empty.",
        "developer_credit": "Shoaib Ait Baadi | All Rights Reserved.",
    },
    LANG_AR: {
        "language": "اللغة",
        "app_summary": "تابع الجرد والإعارة والمتأخرات من مساحة عمل واحدة.",
        "nav_title": "التنقل",
        "nav_go_to": "اذهب إلى",
        "dashboard": "لوحة التحكم",
        "register_book": "تسجيل كتاب جديد",
        "checkout_book": "إعارة كتاب",
        "checkin_book": "استرجاع كتاب",
        "search_reports": "بحث وتقارير",
        "overdue_alerts": "**تنبيهات التأخر:** يوجد {n} طالب/ة لديه(ها) كتب متأخرة.",
        "overdue_alerts_none": "**تنبيهات التأخر:** لا يوجد.",
        "inventory_overview": "نظرة عامة على المخزون",
        "master_inventory": "جرد الكتب الرئيسي",
        "no_books_registered": "لا توجد كتب مسجلة بعد.",
        "overdue_loans": "الكتب المتأخرة",
        "no_overdue": "لا توجد كتب متأخرة. كل شيء على ما يرام!",
        "overdue_loans_count": "يوجد {n} عملية إعارة/إعارة متأخرة.",
        "register_new_book": "تسجيل كتاب جديد",
        "num_id_label": "الرقم العددي (رقم الفهرس المادي)",
        "special_code_label": "الرمز الخاص / الباركود",
        "title_label": "العنوان",
        "category_label": "التصنيف (مثال: الفلسفة، العلوم)",
        "owner_label": "المالك / الجهة المانحة",
        "add_book_btn": "إضافة الكتاب إلى الجرد",
        "checkout_title": "إعارة كتاب إلى الطالب",
        "no_available_books": "لا توجد كتب متاحة للإعارة حالياً.",
        "student_information": "معلومات الطالب",
        "student_name_label": "اسم الطالب (الاسم الكامل)",
        "class_section_label": "القسم / الشعبة (مثال: STE، علوم)",
        "academic_level_label": "المستوى الدراسي (مثال: السنة الأولى، الباكالوريا)",
        "ordinal_number_label": "الرقم الترتيبي ضمن سجل القسم",
        "select_book_label": "اختر الكتاب المراد إعارته",
        "loan_date_label": "تاريخ الإعارة",
        "target_return_label": "التاريخ المستهدف للإرجاع (الحد الأقصى)",
        "target_return_help": "يجب على الطالب إرجاع الكتاب في هذا التاريخ.",
        "confirm_checkout_btn": "تأكيد الإعارة",
        "target_return_before_loan_error": "لا يمكن أن يكون تاريخ الإرجاع المستهدف قبل تاريخ الإعارة.",
        "checkout_success": "تمت الإعارة بنجاح وتم وضع الكتاب كـ (مُعار).",
        "checkin_title": "استرجاع كتاب من الطالب",
        "no_borrowed_books": "لا توجد كتب حالياً بوضعية (مُعار).",
        "select_checkin_label": "اختر الكتاب المراد استرجاعه",
        "confirm_checkin_btn": "تأكيد الاسترجاع",
        "no_active_loans_for_borrowed": "لا توجد إعارات نشطة مرتبطة بالكتب المُعارة حالياً.",
        "checkin_success": "تم الاسترجاع بنجاح وتم وضع الكتاب كـ (متاح).",
        "search_filter_title": "بحث متقدم وفلترة",
        "tab_search_books": "بحث عن الكتب",
        "tab_lookup_students": "استعلام عن إعارات الطلاب",
        "search_by_id": "ابحث بالرقم العددي أو الرمز الخاص",
        "filter_by_category": "فلترة حسب التصنيف",
        "filter_by_status": "فلترة حسب الحالة",
        "status_any": "الكل",
        "status_available": "متاح",
        "status_borrowed": "مُعار",
        "no_books_match_filters": "لا يوجد كتب تطابق الفلاتر الحالية.",
        "student_name_input": "اسم الطالب",
        "class_section_input": "القسم / الشعبة",
        "search_loans_btn": "بحث عن الإعارات",
        "no_active_loans": "لا توجد إعارات نشطة حسب الشروط المحددة.",
        "inventory_metric_total": "إجمالي الكتب",
        "inventory_metric_borrowed": "مُعارة",
        "inventory_metric_available": "متاحة",
        "inventory_metric_overdue": "متأخرة",
        "master_status": "الحالة الحالية",
        "empty_field": "لا يمكن أن يكون الحقل '{label}' فارغاً.",
        "developer_credit": "شعيب آيت باعدي | جميع الحقوق محفوظة.",
    },
}


def t(lang: str, key: str) -> str:
    return TRANSLATIONS.get(lang, {}).get(key, TRANSLATIONS[LANG_EN].get(key, key))


def apply_direction(lang: str):
    # Global styling: font + direction + UI polish.
    direction = "rtl" if lang == LANG_AR else "ltr"
    align = "right" if lang == LANG_AR else "left"
    font_family = (
        'Tahoma, Arial, "Noto Naskh Arabic", "Cairo", sans-serif'
        if lang == LANG_AR
        else "Segoe UI, Arial, sans-serif"
    )

    st.markdown(
        f"""
        <style>
        :root {{
            --surface: rgba(255, 255, 255, 0.88);
            --surface-strong: #ffffff;
            --text: #0b1220;
            --muted: #475569;
            --border: rgba(15, 23, 42, 0.12);
            --primary: #173b6c;
            --primary-strong: #204a86;
            --accent: #d4a64f;
            --shadow: 0 22px 50px rgba(15, 23, 42, 0.12);
        }}
        .stApp {{
            direction: {direction};
            text-align: {align};
            font-family: {font_family};
            color: var(--text);
            background:
                radial-gradient(circle at top left, rgba(212, 166, 79, 0.16), transparent 28%),
                radial-gradient(circle at top right, rgba(23, 59, 108, 0.18), transparent 32%),
                linear-gradient(180deg, #fbfdff 0%, #eef4fa 100%);
        }}
        section.main {{
            color: var(--text);
        }}
        section.main p,
        section.main li,
        section.main label,
        section.main span,
        section.main small {{
            color: var(--text);
        }}
        section.main [data-testid="stMarkdownContainer"] p,
        section.main [data-testid="stMarkdownContainer"] li,
        section.main [data-testid="stMarkdownContainer"] span {{
            color: var(--text);
        }}
        .stApp::before {{
            content: "";
            position: fixed;
            inset: 0;
            pointer-events: none;
            background-image:
                linear-gradient(rgba(255, 255, 255, 0.45) 1px, transparent 1px),
                linear-gradient(90deg, rgba(255, 255, 255, 0.45) 1px, transparent 1px);
            background-size: 72px 72px;
            opacity: 0.14;
            z-index: 0;
        }}
        section.main > div.block-container {{
            position: relative;
            z-index: 1;
            padding-top: 1.1rem;
            padding-bottom: 2rem;
        }}
        [data-testid="stSidebar"] {{
            background: linear-gradient(180deg, rgba(15, 23, 42, 0.98), rgba(22, 47, 83, 0.96));
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }}
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] li,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] span,
        [data-testid="stSidebar"] small,
        [data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] * {{
            color: #f8fafc;
        }}
        [data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] p {{
            color: rgba(248, 250, 252, 0.8);
        }}
        [data-testid="stSidebar"] div[data-baseweb="select"] > div,
        [data-testid="stSidebar"] input,
        [data-testid="stSidebar"] textarea {{
            background: rgba(255, 255, 255, 0.08);
            border-color: rgba(255, 255, 255, 0.12);
            color: #f8fafc;
            caret-color: #f8fafc;
        }}
        [data-testid="stSidebar"] [data-baseweb="select"] span {{
            color: inherit;
        }}
        [data-testid="stSidebar"] input::placeholder,
        [data-testid="stSidebar"] textarea::placeholder {{
            color: rgba(248, 250, 252, 0.55);
        }}
        .hero-shell {{
            display: grid;
            grid-template-columns: 1.4fr 1fr;
            gap: 1rem;
            align-items: stretch;
            padding: 1.25rem 1.35rem;
            border-radius: 26px;
            background: linear-gradient(135deg, rgba(15, 23, 42, 0.98), rgba(29, 78, 137, 0.95));
            color: #fff;
            border: 1px solid rgba(255, 255, 255, 0.12);
            box-shadow: 0 24px 60px rgba(15, 23, 42, 0.18);
        }}
        .hero-copy h1 {{
            margin: 0.15rem 0 0.55rem;
            font-size: 2rem;
            line-height: 1.08;
            letter-spacing: -0.02em;
            color: #fff;
        }}
        .hero-copy p {{
            margin: 0;
            color: rgba(255, 255, 255, 0.8);
            font-size: 0.98rem;
            line-height: 1.6;
        }}
        .eyebrow {{
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            font-size: 0.76rem;
            text-transform: uppercase;
            letter-spacing: 0.14em;
            color: rgba(212, 166, 79, 0.92);
            margin-bottom: 0.45rem;
        }}
        .hero-stats {{
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.75rem;
        }}
        .hero-stat {{
            padding: 0.9rem 1rem;
            border-radius: 18px;
            background: rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.12);
            backdrop-filter: blur(8px);
            min-height: 92px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}
        .hero-stat .label {{
            color: rgba(255, 255, 255, 0.78);
            font-size: 0.82rem;
        }}
        .hero-stat .value {{
            font-size: 1.8rem;
            font-weight: 800;
            line-height: 1;
            color: #fff;
        }}
        .hero-stat--accent {{
            background: linear-gradient(135deg, rgba(212, 166, 79, 0.24), rgba(255, 255, 255, 0.12));
        }}
        .logo-placeholder {{
            min-height: 100%;
            border-radius: 26px;
            padding: 1rem;
            background: linear-gradient(180deg, rgba(255, 255, 255, 0.9), rgba(240, 245, 250, 0.92));
            border: 1px solid var(--border);
            box-shadow: var(--shadow);
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            gap: 0.4rem;
            text-align: center;
        }}
        .logo-placeholder__title {{
            font-size: 0.8rem;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            color: var(--muted);
        }}
        .logo-placeholder__caption {{
            font-size: 1.1rem;
            font-weight: 700;
            color: var(--primary);
        }}
        h1, h2, h3, h4 {{
            font-weight: 800;
            letter-spacing: -0.01em;
            color: var(--text);
        }}
        h3 {{
            margin-top: 1rem;
        }}
        .stButton > button {{
            border-radius: 999px;
            padding: 0.6rem 1rem;
            border: 1px solid transparent;
            background: linear-gradient(135deg, var(--primary), var(--primary-strong));
            color: white;
            box-shadow: 0 12px 24px rgba(23, 59, 108, 0.22);
            transition: transform 0.15s ease, box-shadow 0.15s ease, filter 0.15s ease;
        }}
        .stButton > button:hover {{
            transform: translateY(-1px);
            box-shadow: 0 16px 28px rgba(23, 59, 108, 0.28);
            filter: brightness(1.05);
        }}
        .stTextInput > div > div > input,
        .stTextArea > div > div > textarea,
        div[data-baseweb="select"] > div {{
            border-radius: 14px;
            border-color: rgba(15, 23, 42, 0.15);
            background: rgba(255, 255, 255, 0.92);
            color: var(--text);
            caret-color: var(--primary);
        }}
        .stTextInput > div > div > input::placeholder,
        .stTextArea > div > div > textarea::placeholder {{
            color: #94a3b8;
        }}
        .stTextInput > div > div > input:focus,
        .stTextArea > div > div > textarea:focus {{
            border-color: rgba(23, 59, 108, 0.55);
        }}
        [data-testid="stDataFrame"],
        [data-testid="stTable"] {{
            background: rgba(255, 255, 255, 0.7);
            border-radius: 18px;
            border: 1px solid var(--border);
            box-shadow: var(--shadow);
            overflow: hidden;
        }}
        div[data-testid="stDataFrame"] table {{
            font-size: 14px;
        }}
        div[data-testid="stDataFrame"] table th {{
            background: rgba(23, 59, 108, 0.08);
            color: var(--text) !important;
        }}
        div[data-testid="stDataFrame"] table td,
        div[data-testid="stDataFrame"] table th {{
            padding: 0.6rem 0.7rem;
            color: var(--text) !important;
        }}
        div[data-testid="stMetric"] {{
            background: rgba(255, 255, 255, 0.8);
            border: 1px solid var(--border);
            border-radius: 18px;
            padding: 0.9rem 1rem;
            box-shadow: var(--shadow);
        }}
        div[data-testid="stMetric"] label {{
            color: var(--muted);
        }}
        div[data-testid="stAlert"] p,
        div[data-testid="stAlert"] span {{
            color: inherit;
        }}
        div[data-baseweb="tab-list"] {{
            gap: 0.45rem;
        }}
        button[data-baseweb="tab"] {{
            border-radius: 999px !important;
            border: 1px solid var(--border) !important;
            background: rgba(255, 255, 255, 0.76) !important;
            color: var(--text) !important;
            margin-right: 0.2rem;
        }}
        button[data-baseweb="tab"][aria-selected="true"] {{
            background: linear-gradient(135deg, var(--primary), var(--primary-strong)) !important;
            color: white !important;
            border-color: transparent !important;
        }}
        form {{
            background: rgba(255, 255, 255, 0.82);
            border: 1px solid var(--border);
            border-radius: 22px;
            padding: 1rem 1.05rem;
            box-shadow: var(--shadow);
        }}
        div[data-testid="stAlert"] {{
            border-radius: 16px;
        }}
        @media (max-width: 900px) {{
            .hero-shell {{
                grid-template-columns: 1fr;
            }}
            .hero-copy h1 {{
                font-size: 1.6rem;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def get_books_display_df(books_df: pd.DataFrame, lang: str) -> pd.DataFrame:
    df = books_df.copy()
    if df.empty:
        return df

    df["Current_Status"] = df["Current_Status"].map(lambda value: display_status(value, lang))

    if lang == LANG_AR:
        df = df.rename(
            columns={
                "Book_UID": "معرف الكتاب",
                "Numerical_ID": "الرقم العددي",
                "Special_Code": "الرمز الخاص",
                "Title": "العنوان",
                "Category": "التصنيف",
                "Owner": "المالك / الجهة المانحة",
                "Current_Status": "الحالة الحالية",
            }
        )
    return df


def get_overdue_display_df(overdue_df: pd.DataFrame, lang: str) -> pd.DataFrame:
    if lang != LANG_AR:
        return overdue_df
    df = overdue_df.copy()
    df = df.rename(
        columns={
            "Student_Name": "اسم الطالب",
            "Class_Section": "القسم / الشعبة",
            "Academic_Level": "المستوى الدراسي",
            "Ordinal_Number": "الرقم الترتيبي",
            "Linked_Book": "معرف الكتاب",
            "Loan_Date": "تاريخ الإعارة",
            "Target_Return_Date": "تاريخ الإرجاع المستهدف",
        }
    )
    return df


def get_loans_results_display_df(results_df: pd.DataFrame, lang: str) -> pd.DataFrame:
    if lang != LANG_AR:
        return results_df
    df = results_df.copy()
    df = df.rename(
        columns={
            "Student_Name": "اسم الطالب",
            "Class_Section": "القسم / الشعبة",
            "Academic_Level": "المستوى الدراسي",
            "Ordinal_Number": "الرقم الترتيبي",
            "Book_Title": "عنوان الكتاب",
            "Loan_Date": "تاريخ الإعارة",
            "Target_Return_Date": "تاريخ الإرجاع المستهدف",
        }
    )
    return df



# ---------- Data Access Layer ----------
def _ensure_books_df() -> pd.DataFrame:
    if BOOKS_CSV.exists():
        return _read_csv_table(BOOKS_CSV, BOOK_COLUMNS)
    return pd.DataFrame(columns=BOOK_COLUMNS)


def _ensure_loans_df() -> pd.DataFrame:
    if LOANS_CSV.exists():
        return _read_csv_table(LOANS_CSV, LOAN_COLUMNS)
    return pd.DataFrame(columns=LOAN_COLUMNS)


def load_data():
    books = _ensure_books_df()
    loans = _ensure_loans_df()
    return books, loans


def save_books(df: pd.DataFrame):
    df[BOOK_COLUMNS].to_csv(BOOKS_CSV, index=False)


def save_loans(df: pd.DataFrame):
    df[LOAN_COLUMNS].to_csv(LOANS_CSV, index=False)


# ---------- Utility Functions ----------
def _read_csv_table(path: Path, columns: list[str]) -> pd.DataFrame:
    try:
        df = pd.read_csv(path, dtype=str)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        return pd.DataFrame(columns=columns)

    for col in columns:
        if col not in df.columns:
            df[col] = ""
    return df[columns]


def generate_book_uid() -> str:
    return str(uuid.uuid4())


def sanitize_text(value: str) -> str:
    """Strip and enforce basic validity (no empty values)."""
    if value is None or pd.isna(value):
        return ""
    return str(value).strip()


def normalize_text(value: str) -> str:
    return sanitize_text(value).casefold()


def normalized_series(series: pd.Series) -> pd.Series:
    return series.fillna("").astype(str).str.strip().str.casefold()


def text_contains(series: pd.Series, term: str) -> pd.Series:
    needle = normalize_text(term)
    if not needle:
        return pd.Series(True, index=series.index, dtype=bool)
    return normalized_series(series).str.contains(needle, regex=False, na=False)


def status_matches(series: pd.Series, *status_values: str) -> pd.Series:
    expected = {normalize_text(status) for status in status_values if sanitize_text(status)}
    return normalized_series(series).isin(expected)


def display_status(value: str, lang: str) -> str:
    normalized = normalize_text(value)
    available_values = {normalize_text(STATUS_AVAILABLE_EN), normalize_text(STATUS_AVAILABLE_AR)}
    borrowed_values = {normalize_text(STATUS_BORROWED_EN), normalize_text(STATUS_BORROWED_AR)}
    if normalized in available_values:
        return t(lang, "status_available")
    if normalized in borrowed_values:
        return t(lang, "status_borrowed")
    return sanitize_text(value)


def validate_non_empty(fields: dict, lang: str) -> list[str]:
    errors = []
    for label, value in fields.items():
        if not sanitize_text(value):
            errors.append(t(lang, "empty_field").format(label=label))
    return errors


def get_active_loans(loans_df: pd.DataFrame) -> pd.DataFrame:
    """Return only loans that have not been marked as returned."""
    if loans_df.empty:
        return loans_df
    return loans_df[loans_df["Returned_Date"].fillna("").eq("")]


def get_latest_loan_for_book(loans_df: pd.DataFrame, book_uid: Optional[str]):
    if not book_uid or loans_df.empty:
        return None
    book_loans = loans_df[loans_df["Linked_Book"] == book_uid]
    if book_loans.empty:
        return None
    # Assume most recent by Loan_Date string; convert to datetime for safety
    try:
        book_loans = book_loans.copy()
        book_loans["Loan_Date_dt"] = pd.to_datetime(book_loans["Loan_Date"], errors="coerce")
        latest = book_loans.sort_values("Loan_Date_dt").iloc[-1]
    except Exception:
        latest = book_loans.iloc[-1]
    return latest


def compute_overdue_loans(loans_df: pd.DataFrame) -> pd.DataFrame:
    active_loans = get_active_loans(loans_df)
    if active_loans.empty:
        return active_loans
    df = active_loans.copy()
    df["Target_Return_Date_dt"] = pd.to_datetime(df["Target_Return_Date"], errors="coerce")
    today = pd.to_datetime(date.today())
    df["Is_Overdue"] = df["Target_Return_Date_dt"] < today
    return df[df["Is_Overdue"] == True]  # noqa: E712


def style_inventory_table(df: pd.DataFrame, lang: str) -> pd.io.formats.style.Styler:
    def highlight_status(row):
        # When Arabic is enabled we rename `Current_Status` column,
        # so we check both the original and renamed column keys.
        status = normalize_text(row.get("Current_Status", row.get("الحالة الحالية", "")))
        if status in {normalize_text(STATUS_BORROWED_EN), normalize_text(STATUS_BORROWED_AR)}:
            return ["background-color: #ffcccc; color: #b91c1c"] * len(row)
        if status in {normalize_text(STATUS_AVAILABLE_EN), normalize_text(STATUS_AVAILABLE_AR)}:
            return ["background-color: #ccffcc; color: #0f766e"] * len(row)
        return [""] * len(row)

    align = "right" if lang == LANG_AR else "left"
    return (
        df.style.apply(highlight_status, axis=1)
        .set_properties(
            **{
                "font-family": "inherit",
                "font-size": "14px",
                "text-align": align,
            }
        )
        .set_table_styles([{"selector": "th", "props": [("text-align", align)]}])
    )


def style_overdue_table(df: pd.DataFrame, lang: str) -> pd.io.formats.style.Styler:
    def highlight_overdue(row):
        return ["background-color: #ffdddd; color: #b91c1c"] * len(row)

    align = "right" if lang == LANG_AR else "left"
    return (
        df.style.apply(highlight_overdue, axis=1)
        .set_properties(
            **{
                "font-family": "inherit",
                "font-size": "14px",
                "text-align": align,
            }
        )
        .set_table_styles([{"selector": "th", "props": [("text-align", align)]}])
    )


def render_app_header(lang: str, books_df: pd.DataFrame, loans_df: pd.DataFrame):
    total_books = len(books_df)
    borrowed_books = int(
        status_matches(books_df["Current_Status"], STATUS_BORROWED_EN, STATUS_BORROWED_AR).sum()
    ) if not books_df.empty else 0
    available_books = int(
        status_matches(books_df["Current_Status"], STATUS_AVAILABLE_EN, STATUS_AVAILABLE_AR).sum()
    ) if not books_df.empty else 0
    overdue_books = len(compute_overdue_loans(loans_df))
    hero_title = APP_TITLE_AR if lang == LANG_AR else APP_TITLE

    header_col1, header_col2 = st.columns([1.1, 4.9], gap="large")
    with header_col1:
        logo_path = Path("logo.png")
        if logo_path.exists():
            st.image(str(logo_path), use_container_width=True)
        else:
            st.markdown(
                f"""
                <div class="logo-placeholder">
                    <span class="logo-placeholder__title">{t(lang, "nav_title")}</span>
                    <span class="logo-placeholder__caption">Lycée Al-Jahid</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with header_col2:
        st.markdown(
            f"""
            <div class="hero-shell">
                <div class="hero-copy">
                    <div class="eyebrow">{t(lang, "nav_title")}</div>
                    <h1>{hero_title}</h1>
                    <p>{t(lang, "app_summary")}</p>
                </div>
                <div class="hero-stats">
                    <div class="hero-stat">
                        <span class="label">{t(lang, "inventory_metric_total")}</span>
                        <span class="value">{total_books}</span>
                    </div>
                    <div class="hero-stat">
                        <span class="label">{t(lang, "inventory_metric_available")}</span>
                        <span class="value">{available_books}</span>
                    </div>
                    <div class="hero-stat">
                        <span class="label">{t(lang, "inventory_metric_borrowed")}</span>
                        <span class="value">{borrowed_books}</span>
                    </div>
                    <div class="hero-stat hero-stat--accent">
                        <span class="label">{t(lang, "inventory_metric_overdue")}</span>
                        <span class="value">{overdue_books}</span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ---------- UI Sections ----------
def section_dashboard(books_df: pd.DataFrame, loans_df: pd.DataFrame, lang: str):
    st.subheader(t(lang, "inventory_overview"))
    st.caption(t(lang, "app_summary"))

    st.markdown(f"#### {t(lang, 'master_inventory')}")
    if books_df.empty:
        st.info(t(lang, "no_books_registered"))
    else:
        st.dataframe(
            style_inventory_table(get_books_display_df(books_df, lang), lang),
            use_container_width=True,
        )

    st.markdown(f"#### {t(lang, 'overdue_loans')}")
    overdue_df = compute_overdue_loans(loans_df)
    if overdue_df.empty:
        st.success(t(lang, "no_overdue"))
    else:
        st.warning(t(lang, "overdue_loans_count").format(n=len(overdue_df)))
        overdue_subset = overdue_df[
            [
                "Student_Name",
                "Class_Section",
                "Academic_Level",
                "Ordinal_Number",
                "Linked_Book",
                "Loan_Date",
                "Target_Return_Date",
            ]
        ]
        display_overdue = get_overdue_display_df(overdue_subset, lang)
        st.dataframe(
            style_overdue_table(display_overdue, lang),
            use_container_width=True,
        )


def section_register_book(books_df: pd.DataFrame, lang: str):
    st.subheader(t(lang, "register_new_book"))
    with st.form("register_book_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            numerical_id = st.text_input(t(lang, "num_id_label"))
            special_code = st.text_input(t(lang, "special_code_label"))
            title = st.text_input(t(lang, "title_label"))
        with col2:
            category = st.text_input(t(lang, "category_label"))
            owner = st.text_input(t(lang, "owner_label"))

        submitted = st.form_submit_button(t(lang, "add_book_btn"))

    if not submitted:
        return

    fields = {
        t(lang, "num_id_label"): numerical_id,
        t(lang, "special_code_label"): special_code,
        t(lang, "title_label"): title,
        t(lang, "category_label"): category,
        t(lang, "owner_label"): owner,
    }
    errors = validate_non_empty(fields, lang)

    # Duplicate checks
    if not books_df.empty:
        existing_numerical_ids = set(normalized_series(books_df["Numerical_ID"]))
        existing_special_codes = set(normalized_series(books_df["Special_Code"]))
        numerical_id_key = normalize_text(numerical_id)
        special_code_key = normalize_text(special_code)

        if numerical_id_key and numerical_id_key in existing_numerical_ids:
            errors.append(
                "A book with this Numerical ID already exists."
                if lang == LANG_EN
                else "يوجد كتاب بنفس الرقم العددي بالفعل."
            )
        if special_code_key and special_code_key in existing_special_codes:
            errors.append(
                "A book with this Special Code already exists."
                if lang == LANG_EN
                else "يوجد كتاب بنفس الرمز الخاص بالفعل."
            )

    if errors:
        for err in errors:
            st.error(err)
        return

    new_row = {
        "Book_UID": generate_book_uid(),
        "Numerical_ID": sanitize_text(numerical_id),
        "Special_Code": sanitize_text(special_code),
        "Title": sanitize_text(title),
        "Category": sanitize_text(category),
        "Owner": sanitize_text(owner),
        "Current_Status": "Available",
    }

    updated_books = pd.concat([books_df, pd.DataFrame([new_row])], ignore_index=True)
    save_books(updated_books)
    st.success(
        "Book successfully registered and marked as Available."
        if lang == LANG_EN
        else "تم تسجيل الكتاب بنجاح ووضعه كـ (متاح)."
    )


def section_checkout_book(books_df: pd.DataFrame, loans_df: pd.DataFrame, lang: str):
    st.subheader(t(lang, "checkout_title"))

    available_books = books_df[status_matches(books_df["Current_Status"], STATUS_AVAILABLE_EN, STATUS_AVAILABLE_AR)]
    if available_books.empty:
        st.info(t(lang, "no_available_books"))
        return

    with st.form("checkout_form", clear_on_submit=True):
        st.markdown(f"**{t(lang, 'student_information')}**")
        col1, col2 = st.columns(2)
        with col1:
            student_name = st.text_input(t(lang, "student_name_label"))
            class_section = st.text_input(t(lang, "class_section_label"))
            academic_level = st.text_input(t(lang, "academic_level_label"))
        with col2:
            ordinal_number = st.text_input(t(lang, "ordinal_number_label"))

            book_label_map = {
                f"{row['Title']} | {row['Numerical_ID']} | {row['Special_Code']}": row["Book_UID"]
                for _, row in available_books.iterrows()
            }
            book_choice_label = st.selectbox(
                t(lang, "select_book_label"),
                options=list(book_label_map.keys()),
            )

            default_loan_date = date.today()
            loan_date = st.date_input(t(lang, "loan_date_label"), value=default_loan_date)
            default_return_date = default_loan_date + timedelta(days=14)
            target_return_date = st.date_input(
                t(lang, "target_return_label"),
                value=default_return_date,
                help=t(lang, "target_return_help"),
            )

        submitted = st.form_submit_button(t(lang, "confirm_checkout_btn"))

    if not submitted:
        return

    fields = {
        t(lang, "student_name_label"): student_name,
        t(lang, "class_section_label"): class_section,
        t(lang, "academic_level_label"): academic_level,
        t(lang, "ordinal_number_label"): ordinal_number,
        t(lang, "select_book_label"): book_choice_label,
    }
    errors = validate_non_empty(fields, lang)
    if target_return_date < loan_date:
        errors.append(t(lang, "target_return_before_loan_error"))

    if errors:
        for err in errors:
            st.error(err)
        return

    book_uid = book_label_map[book_choice_label]

    new_loan = {
        "Student_Name": sanitize_text(student_name),
        "Class_Section": sanitize_text(class_section),
        "Academic_Level": sanitize_text(academic_level),
        "Ordinal_Number": sanitize_text(ordinal_number),
        "Linked_Book": book_uid,
        "Loan_Date": loan_date.isoformat(),
        "Target_Return_Date": target_return_date.isoformat(),
        "Returned_Date": "",
    }

    updated_loans = pd.concat([loans_df, pd.DataFrame([new_loan])], ignore_index=True)
    save_loans(updated_loans)

    # Update book status to Borrowed
    updated_books = books_df.copy()
    updated_books.loc[updated_books["Book_UID"] == book_uid, "Current_Status"] = STATUS_BORROWED_EN
    save_books(updated_books)

    st.success(t(lang, "checkout_success"))


def section_checkin_book(books_df: pd.DataFrame, loans_df: pd.DataFrame, lang: str):
    st.subheader(t(lang, "checkin_title"))

    borrowed_books = books_df[status_matches(books_df["Current_Status"], STATUS_BORROWED_EN, STATUS_BORROWED_AR)]
    if borrowed_books.empty:
        st.info(t(lang, "no_borrowed_books"))
        return

    with st.form("checkin_form"):
        book_label_map = {}
        display_labels = []
        for _, row in borrowed_books.iterrows():
            latest_loan = get_latest_loan_for_book(loans_df, row["Book_UID"])
            if latest_loan is not None and str(latest_loan.get("Returned_Date", "")).strip() == "":
                label = (
                    f"{row['Title']} | {row['Numerical_ID']} | "
                    f"{latest_loan['Student_Name']} ({latest_loan['Class_Section']})"
                )
                book_label_map[label] = row["Book_UID"]
                display_labels.append(label)

        if not display_labels:
            st.info(t(lang, "no_active_loans_for_borrowed"))
            return

        chosen_label = st.selectbox(t(lang, "select_checkin_label"), options=display_labels)
        confirm = st.form_submit_button(t(lang, "confirm_checkin_btn"))

    if not confirm:
        return

    book_uid = book_label_map[chosen_label]
    today_str = date.today().isoformat()

    # Mark corresponding loan as returned (latest active loan for that book)
    updated_loans = loans_df.copy()
    latest_loan_idx = None
    active_loans = get_active_loans(loans_df)
    active_for_book = active_loans[active_loans["Linked_Book"] == book_uid]
    if not active_for_book.empty:
        latest_loan = get_latest_loan_for_book(active_for_book, book_uid)
        if latest_loan is not None:
            latest_loan_idx = latest_loan.name

    if latest_loan_idx is not None:
        updated_loans.loc[latest_loan_idx, "Returned_Date"] = today_str
        save_loans(updated_loans)

    # Update book status to Available
    updated_books = books_df.copy()
    updated_books.loc[updated_books["Book_UID"] == book_uid, "Current_Status"] = STATUS_AVAILABLE_EN
    save_books(updated_books)

    st.success(t(lang, "checkin_success"))


def section_search(books_df: pd.DataFrame, loans_df: pd.DataFrame, lang: str):
    st.subheader(t(lang, "search_filter_title"))

    tab_books, tab_students = st.tabs([t(lang, "tab_search_books"), t(lang, "tab_lookup_students")])

    with tab_books:
        col1, col2, col3 = st.columns(3)
        with col1:
            search_id = st.text_input(t(lang, "search_by_id"))
        with col2:
            category_filter = st.text_input(t(lang, "filter_by_category"))
        with col3:
            status_options = ["Any", "Available", "Borrowed"]
            status_filter = st.selectbox(
                t(lang, "filter_by_status"),
                options=status_options,
                format_func=lambda v: (
                    t(lang, "status_any")
                    if v == "Any"
                    else t(lang, "status_available")
                    if v == "Available"
                    else t(lang, "status_borrowed")
                ),
            )

        filtered = books_df.copy()
        if search_id:
            filtered = filtered[text_contains(filtered["Numerical_ID"], search_id) | text_contains(filtered["Special_Code"], search_id)]
        if category_filter:
            filtered = filtered[text_contains(filtered["Category"], category_filter)]
        if status_filter != "Any":
            if status_filter == "Available":
                filtered = filtered[status_matches(filtered["Current_Status"], STATUS_AVAILABLE_EN, STATUS_AVAILABLE_AR)]
            else:
                filtered = filtered[status_matches(filtered["Current_Status"], STATUS_BORROWED_EN, STATUS_BORROWED_AR)]

        if filtered.empty:
            st.info(t(lang, "no_books_match_filters"))
        else:
            st.dataframe(
                style_inventory_table(get_books_display_df(filtered, lang), lang),
                use_container_width=True,
            )

    with tab_students:
        col1, col2 = st.columns(2)
        with col1:
            student_name = st.text_input(t(lang, "student_name_input"))
        with col2:
            class_section = st.text_input(t(lang, "class_section_input"))

        if st.button(t(lang, "search_loans_btn")):
            active_loans = get_active_loans(loans_df)
            results = active_loans.copy()

            if student_name:
                results = results[text_contains(results["Student_Name"], student_name)]
            if class_section:
                results = results[text_contains(results["Class_Section"], class_section)]

            if results.empty:
                st.info(t(lang, "no_active_loans"))
            else:
                # Attach book titles for readability
                books_map = books_df.set_index("Book_UID")["Title"].to_dict()
                results = results.copy()
                results["Book_Title"] = results["Linked_Book"].map(books_map)

                display_df = results[
                    [
                        "Student_Name",
                        "Class_Section",
                        "Academic_Level",
                        "Ordinal_Number",
                        "Book_Title",
                        "Loan_Date",
                        "Target_Return_Date",
                    ]
                ]
                display_df = get_loans_results_display_df(display_df, lang)
                st.dataframe(display_df, use_container_width=True)


# ---------- Main App ----------
def main():
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="📚",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.session_state.setdefault("lang", DEFAULT_LANG)
    lang = st.session_state.get("lang", DEFAULT_LANG)
    apply_direction(lang)

    books_df, loans_df = load_data()
    render_app_header(lang, books_df, loans_df)

    st.divider()

    with st.sidebar:
        lang = st.selectbox(
            t(lang, "language"),
            options=[LANG_EN, LANG_AR],
            index=0 if st.session_state["lang"] == LANG_EN else 1,
            format_func=lambda v: "English" if v == LANG_EN else "العربية",
        )

        st.session_state["lang"] = lang

        apply_direction(lang)

        st.markdown(f"### {t(lang, 'nav_title')}")
        st.caption(t(lang, "app_summary"))
        page = st.radio(
            t(lang, "nav_go_to"),
            options=["dashboard", "register_book", "checkout_book", "checkin_book", "search_reports"],
            format_func=lambda v: t(lang, v),
            label_visibility="collapsed",
        )

        # Quick overdue summary
        overdue_df = compute_overdue_loans(loans_df)
        if not overdue_df.empty:
            st.markdown(
                t(lang, "overdue_alerts").format(n=len(overdue_df))
            )
        else:
            st.markdown(t(lang, "overdue_alerts_none"))

    if page == "dashboard":
        section_dashboard(books_df, loans_df, lang)
    elif page == "register_book":
        section_register_book(books_df, lang)
    elif page == "checkout_book":
        section_checkout_book(books_df, loans_df, lang)
    elif page == "checkin_book":
        section_checkin_book(books_df, loans_df, lang)
    elif page == "search_reports":
        section_search(books_df, loans_df, lang)

    st.divider()
    footer_lang = st.session_state.get("lang", DEFAULT_LANG)
    credit = t(footer_lang, "developer_credit")
    st.markdown(f"<center>{credit}</center>", unsafe_allow_html=True)


if __name__ == "__main__":
    main()

