## Lycée Al-Jahid – Library Inventory & Circulation Management

This is a lightweight, cloud‑friendly Streamlit app to replace manual paper logs for the Lycée Al-Jahid library.  
It manages the **Master Book Inventory** and the **Circulation Ledger** with real‑time status, overdue alerts, and strict data validation.

### 1. Features

- **Master Book Inventory**
  - Tracks `Book_UID`, `Numerical_ID`, `Special_Code`, `Title`, `Category`, `Owner`, and `Current_Status` (`Available` / `Borrowed`).
  - Prevents duplicate `Numerical_ID` and `Special_Code`.
  - Conditional formatting: **green** for available, **red** for borrowed.

- **Circulation Ledger**
  - Records `Student_Name`, `Class_Section`, `Academic_Level`, `Ordinal_Number`, `Linked_Book`, `Loan_Date`, and `Target_Return_Date`.
  - Tracks returns using an internal `Returned_Date` column so active vs. historical loans are clearly separated.
  - Automatic **overdue detection** based on `Target_Return_Date`.

- **Modules / Screens**
  - **Dashboard** – global stats, full inventory table, and overdue list.
  - **Register New Book** – sanitized admin form with duplicate‑ID protection.
  - **Check-out Book** – enforces that only `Available` books can be borrowed.
  - **Check-in Book** – instantly marks items as `Available` on return.
  - **Search & Reports** – fast filters for books and student‑level loan lookup.

- **Branding & Credit**
  - Header reserved for the official **“Lycée Al-Jahid”** logo.
  - Footer: `Developed & Supervised by Shoaib Ait Baadi | Student Council President.`

### 2. Installation

1. Install Python (3.10+ recommended).
2. In a terminal, navigate to the project folder:

```bash
cd "c:\Users\Pc\Downloads\css"
```

3. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
.venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Running the App

From the project folder:

```bash
streamlit run app.py
```

The app will open in your browser (usually at `http://localhost:8501`).

### 4. Data Storage & Cloud Sync

- The app uses two CSV files in the **same folder** as `app.py`:
  - `books_inventory.csv` – Master Book Inventory.
  - `circulation_ledger.csv` – Circulation Ledger.
- If they do not exist, the app creates them automatically with the correct schema.

To get **zero‑cost cloud persistence and multi‑device access**:

- Put this folder under **Git version control** and sync it with **GitHub** or any cloud‑synced storage (OneDrive, Google Drive, etc.).
- All library PCs and authorized devices should:
  - Pull/sync the same repository/folder.
  - Run `streamlit run app.py` against the shared folder.

Because the CSVs live inside that shared folder, all devices see the **same real‑time inventory and circulation data**.

### 5. Logo Setup

- Place the official Lycée Al-Jahid logo image in the project folder as:

```text
logo.png
```

- On the next app reload, the logo will appear in the header automatically.

### 6. Data Validation Rules

- All form fields for:
  - New books, and
  - Student loans (check‑out)
  must be **non‑empty**.
- The app also enforces:
  - No duplicate `Numerical_ID`.
  - No duplicate `Special_Code`.
  - `Target_Return_Date` must be **on or after** `Loan_Date`.
- Check‑out is only allowed for books whose `Current_Status` is **Available**.
- Check‑in instantly switches the related book’s `Current_Status` back to **Available** across the entire system.

### 7. Notes & Extensions

- The `Returned_Date` column in the circulation CSV is a technical addition to distinguish **active** vs **historical** loans; it is not required to be shown in printed reports.
- You can adjust the default loan period (currently 14 days) in `app.py` inside the `section_checkout_book` function.
- For stricter access control, you can run the app behind a VPN or restrict access at the network level.

