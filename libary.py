import streamlit as st
import pandas as pd

st.set_page_config(page_title="Library System", layout="centered")

# ---------- SESSION STATE ----------
if "library" not in st.session_state:
    st.session_state.library = []
if "book_id" not in st.session_state:
    st.session_state.book_id = 1
# ---------- CUSTOM CSS (Background + Watermark) ----------
st.markdown("""
<style>
.stApp {
    background-image: url("https://www.invertisuniversity.ac.in/uploads/image/20260306122238.webp");
    background-size: cover;
    background-attachment: fixed;
}

.watermark {
    position: fixed;
    bottom: 10px;
    right: 15px;
    opacity: 0.3;
    font-size: 20px;
    color: #FFFFFF;
}

.title {
    color: black;
    text-align: center;
    text-size: 20px;
}
.View Books{
    Name='text-align: center'
    Id='text-align: center'
    Quantity='text-align: center'    
}
</style>

<div class="watermark">🐍 Python Streamlit App</div>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown("<h1 style='color:black;background:linear-gradient(#0066ff,#ffffff,#0033cc);border-radius:10px'>📚 LIBRAY MANAGEMENT SYSTEM</h1>", unsafe_allow_html=True)
st.write("")
# ---------- MENU ----------
menu = st.sidebar.selectbox("Menu", ["Add Book", "Issue Book", "Return Book", "View Books"])

# ---------- ADD BOOK ----------
if menu == "Add Book":
    st.markdown("<h2 style='color:black;background:linear-gradient(#3399ff,#66ffff,#6666ff);width:40%;border-radius:10px;padding:8px 16px;display:inline-block;'>➕ Add Book</h2>",unsafe_allow_html=True)
    st.write("")
    Name = st.text_input("Enter Book Name")
    Quantity = st.number_input("Enter Quantity", min_value=1, step=1)

    if st.button("Add Book"):
        if not Name:
            st.warning("Please enter book name")
        else:
            st.session_state.library.append({
                "Id": st.session_state.book_id,
                "Name": Name,
                "Quantity": Quantity
            })
            st.session_state.book_id += 1
            st.success(f"Book '{Name}' added successfully!")

# ---------- ISSUE BOOK ----------
elif menu == "Issue Book":
    st.markdown("<h2 style='color:black;background:linear-gradient(#3399ff,#66ffff,#6666ff);width:40%;border-radius:10px;padding:8px 16px;display:inline-block;'>📖 Issue Book</h2>",unsafe_allow_html=True)
    st.write("")
    Name = st.text_input("Enter Book Name")
    if st.button("Issue Book"):
        for book in st.session_state.library:
            if book["Name"].lower() == Name.lower():
                if book["Quantity"] > 0:
                    book["Quantity"] -= 1
                    st.success(f"{Name} issued successfully")
                else:
                    st.error("Book out of stock")
                break
        else:
            st.warning("Book ID not found")

# ---------- RETURN BOOK ----------
elif menu == "Return Book":
    st.markdown("<h2 style='color:black;background:linear-gradient(#3399ff,#66ffff,#6666ff);width:50%;border-radius:10px;padding:8px 16px;display:inline-block;'>🔄 Return Book</h2>",unsafe_allow_html=True)
    st.write("")
    Name = st.text_input("Enter Book Name")

    if st.button("Return Book"):
        for book in st.session_state.library:
            if book["Name"].lower() == Name.lower():
                book["Quantity"] += 1
                st.success(f"{Name} returned successfully")
                break
        else:
            st.session_state.library.append({"Name": Name, "Quantity": 1})
            st.success(f"{Name} added to library")

# ---------- VIEW BOOKS ----------
elif menu == "View Books":
    st.markdown("<h2 style='color:black;background:linear-gradient(#3399ff,#66ffff,#6666ff);width:40%;border-radius:10px;padding:8px 16px;display:inline-block;'>📋 Book List</h2>",unsafe_allow_html=True)
    st.write("")
    if len(st.session_state.library) == 0:
        st.info("No books available")
    else:
        df = pd.DataFrame(st.session_state.library)
        df = df.set_index("Id")   # 👈 THIS IS THE INDEX
        st.dataframe(df)