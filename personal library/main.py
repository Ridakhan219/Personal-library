import streamlit as st

# --- 1. SETTINGS & STYLING ---
st.set_page_config(page_title="Personal Book Vault", page_icon="📚", layout="wide")

# Custom CSS to make the app look "Premium"
st.markdown("""
    <style>
    .stMetric {
             background-color: #ffffff; padding: 15px; border-radius: 10px; border: 1px solid #e6e9ef;
  }
    .stTabs [data-baseweb="tab-list"] { gap: 24px; }
    .stTabs [data-baseweb="tab"] { height: 50px; white-space: pre-wrap; background-color: #f0f2f6; border-radius: 10px 10px 0px 0px; gap: 1px; }
    </style>
    """, unsafe_allow_html=True)

# --- 2. DATA PERSISTENCE (The Memory) ---
if "library" not in st.session_state:
    st.session_state.library = []

# --- 3. HEADER ---
st.title("📚 Personal Book Vault")
st.write("Manage your reading journey and track your literary statistics.")

# --- 4. SIDEBAR (The Control Panel) ---
with st.sidebar:
    st.image("https://img.icons8.com/clouds/200/books.png") # Adds a nice graphic
    st.header("Add a New Masterpiece")
    with st.form("add_book_form", clear_on_submit=True):
        title = st.text_input("Book Title", placeholder="e.g. Atomic Habits")
        author = st.text_input("Author Name", placeholder="e.g. James Clear")
        col_y, col_g = st.columns(2)
        year = col_y.number_input("Year", 1000, 2026, 2024)
        genre = col_g.selectbox("Genre", ["Fiction", "Non-Fiction", "Sci-Fi", "History", "Business", "Other"])
        read_status = st.toggle("Mark as Read") # A toggle looks cooler than a checkbox
        
        if st.form_submit_button("✨ Add to Vault"):
            if title and author:
                new_book = {"title": title, "author": author, "year": year, "genre": genre, "read": read_status}
                st.session_state.library.append(new_book)
                st.toast(f"Successfully added {title}!", icon='✅')
            else:
                st.error("Please fill in the title and author.")

# --- 5. THE DASHBOARD (Main Screen) ---
# Calculations for the Stats
total_books = len(st.session_state.library)
read_books = sum(1 for b in st.session_state.library if b['read'])
percent = (read_books / total_books * 100) if total_books > 0 else 0

# Stats Row
m1, m2, m3 = st.columns(3)
m1.metric("Total Library", total_books)
m2.metric("Books Read", read_books)
m3.metric("Reading Goal", f"{percent:.1f}%")

st.write("---")

# Navigation Tabs
tab_list, tab_search, tab_analytics = st.tabs(["📂 Your Collection", "🔍 Smart Search", "📈 Reading Analytics"])

with tab_list:
    if not st.session_state.library:
        st.info("Your vault is empty. Start adding books from the sidebar!")
    else:
        # Show books in a nice grid
        for i, book in enumerate(st.session_state.library):
            with st.expander(f"{'📖' if book['read'] else '⏳'} {book['title']} by {book['author']}"):
                c1, c2 = st.columns([3, 1])
                with c1:
                    st.write(f"**Year:** {book['year']} | **Genre:** {book['genre']}")
                with c2:
                    if st.button("🗑️ Remove", key=f"del_{i}"):
                        st.session_state.library.pop(i)
                        st.rerun()

with tab_search:
    query = st.text_input("Search by title, author, or genre...", placeholder="Start typing...")
    if query:
        matches = [b for b in st.session_state.library if query.lower() in b['title'].lower() or query.lower() in b['author'].lower()]
        if matches:
            for b in matches:
                st.write(f"🎯 **{b['title']}** - {b['author']} ({b['genre']})")
        else:
            st.warning("No matches found.")

with tab_analytics:
    if total_books > 0:
        st.subheader("Reading Progress")
        st.progress(percent / 100)
        st.write(f"You have completed {read_books} out of {total_books} books in your library.")
    else:
        st.write("Add books to see your reading analytics!")

# Footer
st.markdown("---")
st.markdown("<center>Proudly Built by <b>Rida Khan</b> | Data-Driven Library Manager</center>", unsafe_allow_html=True)