
import streamlit as st
import pandas as pd
import hashlib
import re
import os
from collections import Counter

st.set_page_config(page_title="Textly", page_icon="📊", layout="wide")

st.title("📊 TEXTLY")
st.subheader("Turn Words Into Insights")

FILE = "users.xlsx"

def get_users():
    if os.path.exists(FILE):
        return pd.read_excel(FILE)
    return pd.DataFrame(columns=["Name", "Email", "Password"])

def register(name, email, password):
    df = get_users()
    if email.lower() in df["Email"].astype(str).str.lower().values:
        return False
    new = pd.DataFrame([{
        "Name": name,
        "Email": email.lower(),
        "Password": hashlib.sha256(password.encode()).hexdigest()
    }])
    df = pd.concat([df, new], ignore_index=True)
    df.to_excel(FILE, index=False)
    return True

def login(email, password):
    df = get_users()
    if df.empty:
        return False
    hashed = hashlib.sha256(password.encode()).hexdigest()
    match = df[
        (df["Email"].str.lower() == email.lower()) &
        (df["Password"] == hashed)
    ]
    return not match.empty

menu = st.sidebar.selectbox(
    "Navigate",
    ["Home", "Dashboard", "Text Analysis", "Services", "Reports", "About", "Payment"]
)

if "logged" not in st.session_state:
    st.session_state.logged = False

if menu == "Home":
    st.header("Welcome to Textly")
    st.write("Your simple platform for understanding text data.")

    login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

    with login_tab:
        st.subheader("Login to your account")
        email = st.text_input("Email", key="login_email")
        password = st.text_input("Password", type="password", key="login_pass")

        if st.button("Login"):
            if login(email, password):
                st.session_state.logged = True
                st.success("Login successful!")
            else:
                st.error("Invalid login. Please sign up first.")

    with signup_tab:
        st.subheader("Create a new account")
        name = st.text_input("Full Name")
        new_email = st.text_input("Email")
        new_password = st.text_input("Password", type="password")
        confirm = st.text_input("Confirm Password", type="password")

        if st.button("Create Account"):
            if not name or not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", new_email):
                st.error("Enter a valid name and email.")
            elif len(new_password) < 6:
                st.error("Password must have at least 6 characters.")
            elif new_password != confirm:
                st.error("Passwords do not match.")
            elif register(name, new_email, new_password):
                st.success("Account created! Now login.")
            else:
                st.error("Email already registered.")

elif menu == "About":
    st.header("About Us")
    st.write("Textly is a demonstration text analytics platform.")
    st.write("We help users explore and understand written information.")
    st.subheader("Contact Us")
    st.markdown("[Email Textly](mailto:yourteam@example.com?subject=Textly%20Enquiry)")

elif menu == "Payment":
    st.header("Payment")
    st.write("Support our project with a minimum contribution of ₹1.")
    st.info("Connect a real payment gateway to accept payments.")
    st.link_button("Open Payment Gateway", "https://razorpay.com/payment-links/")

elif menu == "Dashboard":
    if st.session_state.logged:
        st.header("Your Dashboard")
        st.success("Welcome to your Textly workspace!")
        a, b, c = st.columns(3)
        a.metric("Documents", "0")
        b.metric("Words Analysed", "0")
        c.metric("Reports", "0")
    else:
        st.warning("Please login from the Home page.")

elif menu == "Text Analysis":
    if st.session_state.logged:
        st.header("Text Analytics Tool")
        text = st.text_area("Paste your text here")

        if st.button("Analyse Text"):
            if text.strip():
                words = re.findall(r"\b\w+\b", text.lower())
                sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]

                a, b, c = st.columns(3)
                a.metric("Word Count", len(words))
                b.metric("Character Count", len(text))
                c.metric("Sentences", len(sentences))

                st.subheader("Most Frequent Words")
                common = Counter(words).most_common(10)
                if common:
                    st.bar_chart(pd.DataFrame(common, columns=["Word", "Frequency"]).set_index("Word"))
            else:
                st.warning("Please enter some text.")
    else:
        st.warning("Please login first.")

elif menu == "Services":
    st.header("Our Services")
    st.write("• Text Analysis")
    st.write("• Word Frequency Analysis")
    st.write("• Document Insights")
    st.write("• Data Visualization")

elif menu == "Reports":
    st.header("Reports")
    st.info("Your generated reports will appear here.")

st.divider()
st.caption("Textly | Text Analytics Assignment")
