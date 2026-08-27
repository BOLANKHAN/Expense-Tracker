# =====================================================
# EXPENSE TRACKER
# SQLite3 + Pandas + Matplotlib + Streamlit
# =====================================================

# SQLite3: Database ke liye
import sqlite3
# Pandas: Data read aur analysis ke liye
import pandas as pd
# Matplotlib: Graph ke liye
import matplotlib.pyplot as plt
# Streamlit: Web dashboard ke liye
import streamlit as st
# =====================================================
# 1. STREAMLIT PAGE SETTINGS
# =====================================================

# Streamlit: Page ki settings
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# Streamlit: Main title
st.title("💰 Expense Tracker")


# =====================================================
# 2. DATABASE CONNECTION
# =====================================================

# SQLite3: Database se connection
def connect_db():
    return sqlite3.connect("Expenses43.db")


# =====================================================
# 3. DATABASE TABLE
# =====================================================

conn = connect_db()

# SQLite3: Basic table create
conn.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    Category TEXT,
    Amount INTEGER
)
""")

conn.commit()

# =====================================================
# 4. ADD MISSING COLUMNS
# =====================================================

# SQLite3: Existing table ke columns check
columns = pd.read_sql_query(
    "PRAGMA table_info(expenses)",
    conn
)

# Existing column names
column_names = columns["name"].tolist()

# SQLite3: Item column agar missing ho
if "Item" not in column_names:

    conn.execute(
        "ALTER TABLE expenses ADD COLUMN Item TEXT"
    )


# SQLite3: Description column agar missing ho
if "Description" not in column_names:

    conn.execute(
        "ALTER TABLE expenses ADD COLUMN Description TEXT"
    )


# Changes save
conn.commit()

# Connection close
conn.close()


# =====================================================
# 5. LOAD DATA
# =====================================================

# SQLite3 + Pandas: Database se data lena
def load_data():

    conn = connect_db()

    # SQL: Complete expense data
    query = """
    SELECT
        rowid AS ID,
        Item,
        Category,
        Description,
        Amount
    FROM expenses
    """

    # Pandas: SQL data ko DataFrame mein convert
    df = pd.read_sql_query(
        query,
        conn
    )

    conn.close()

    return df


# =====================================================
# 6. SIDEBAR
# =====================================================

# Streamlit: Sidebar heading
st.sidebar.title("💰 Expense Tracker")

# Streamlit: Navigation menu
menu = st.sidebar.radio(
    "Navigation",
    [
        "📊 Dashboard",
        "➕ Add Expense"
    ]
)


# =====================================================
# 7. ADD EXPENSE
# =====================================================

if menu == "➕ Add Expense":

    st.header("➕ Add New Expense")

    st.write(
        "Enter your expense details below."
    )

    # Streamlit: Item
    item = st.text_input(
        "Item",
        placeholder="e.g. Petrol"
    )

    # Streamlit: Category
    category = st.selectbox(
        "Category",
        [
            "Food",
            "Transport",
            "Shopping",
            "Bills",
            "Education",
            "Other"
        ]
    )

    # Streamlit: Description
    description = st.text_input(
        "Description",
        placeholder="e.g. Bike mein petrol"
    )

    # Streamlit: Amount
    amount = st.number_input(
        "Amount",
        min_value=1,
        value=100
    )


    # Streamlit: Add button
    if st.button(
        "➕ Add Expense",
        type="primary"
    ):

        # Empty fields check
        if item == "" or description == "":

            st.warning(
                "Please enter Item and Description."
            )

        else:

            # SQLite3: Database connection
            conn = connect_db()

            # SQLite3: Expense save
            conn.execute(
                """
                INSERT INTO expenses
                (Item, Category, Description, Amount)
                VALUES (?, ?, ?, ?)
                """,
                (
                    item,
                    category,
                    description,
                    amount
                )
            )

            # SQLite3: Changes save
            conn.commit()

            # SQLite3: Connection close
            conn.close()

            # Streamlit: Success message
            st.success(
                "Expense Added Successfully! ✅"
            )

            # Streamlit: Dashboard update
            st.rerun()


# =====================================================
# 8. DASHBOARD
# =====================================================

elif menu == "📊 Dashboard":

    # Pandas: Latest database data
    df = load_data()

    st.header("📊 Expense Dashboard")

    st.write(
        "Track and analyze your expenses easily."
    )


    # =================================================
    # CHECK DATA
    # =================================================

    if df.empty:

        st.info(
            "No expenses available. "
            "Please add an expense."
        )

    else:

        # =================================================
        # PANDAS ANALYSIS
        # =================================================

        # Pandas: Total expense
        total_expense = df["Amount"].sum()

        # Pandas: Average expense
        average_expense = df["Amount"].mean()

        # Pandas: Number of categories
        total_categories = df["Category"].nunique()

        # Pandas: Number of records
        total_records = len(df)


        # =================================================
        # DASHBOARD CARDS
        # =================================================

        col1, col2, col3, col4 = st.columns(4)


        # Streamlit: Total expense
        col1.metric(
            "💸 Total Expense",
            f"Rs. {total_expense:,.0f}"
        )


        # Streamlit: Average expense
        col2.metric(
            "📊 Average Expense",
            f"Rs. {average_expense:,.0f}"
        )


        # Streamlit: Categories
        col3.metric(
            "📁 Categories",
            total_categories
        )


        # Streamlit: Total records
        col4.metric(
            "🧾 Expenses",
            total_records
        )


        st.divider()


        # =================================================
        # EXPENSE TABLE
        # =================================================

        st.subheader("📋 Expense Records")

        # Streamlit: Complete table
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )


        st.divider()


        # =================================================
        # CATEGORY WISE ANALYSIS
        # =================================================

        st.subheader(
            "📊 Category Wise Expenses"
        )

        # Pandas: Category wise total
        category_expense = df.groupby(
            "Category"
        )["Amount"].sum()


        # =================================================
        # MATPLOTLIB
        # =================================================

        # Matplotlib: Graph create
        fig, ax = plt.subplots(
            figsize=(10, 4)
        )


        # Matplotlib: Bar chart
        ax.bar(
            category_expense.index,
            category_expense.values
        )


        # Matplotlib: X-axis
        ax.set_xlabel(
            "Category"
        )


        # Matplotlib: Y-axis
        ax.set_ylabel(
            "Amount"
        )


        # Matplotlib: Graph title
        ax.set_title(
            "Category Wise Expenses"
        )


        # Matplotlib: Layout
        plt.tight_layout()


        # =================================================
        # MATPLOTLIB → STREAMLIT
        # =================================================

        # Streamlit: Graph display
        st.pyplot(fig)