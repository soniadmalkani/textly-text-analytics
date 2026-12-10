
import streamlit as st
import pandas as pd
import hashlib
import os
import re
from collections import Counter
from datetime import datetime

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Textly | Text Analytics",
    page_icon="📊",
    layout="wide"
)

FILE = "users.xlsx"

PAYMENT_LINK = "https://rzp.io/rzp/73Sow2Ad"

CONTACT_EMAIL = "YOUR_EMAIL@gmail.com"


# ---------------------------------
# USER DATABASE
# ---------------------------------

def get_users():
    if os.path.exists(FILE):
        try:
            df = pd.read_excel(FILE)

            # Support older versions of the Excel file
            if "Password" not in df.columns:
                if "Password_Hash" in df.columns:
                    df["Password"] = df["Password_Hash"]
                else:
                    df["Password"] = ""

            if "Email" not in df.columns:
                df["Email"] = ""

            if "Name" not in df.columns:
                df["Name"] = ""

            if "Date" not in df.columns:
                df["Date"] = ""

            return df[["Name", "Email", "Password", "Date"]]

        except Exception:
            pass

    return pd.DataFrame(
        columns=["Name", "Email", "Password", "Date"]
    )


def register(name, email, password):
    df = get_users()

    if email.lower() in df["Email"].astype(str).str.lower().values:
        return False

    hashed = hashlib.sha256(password.encode()).hexdigest()

    new_user = pd.DataFrame([{
        "Name": name,
        "Email": email.lower(),
        "Password": hashed,
        "Date": datetime.now().strftime("%d-%m-%Y")
    }])

    df = pd.concat([df, new_user], ignore_index=True)
    df.to_excel(FILE, index=False)

    return True


def check_login(email, password):
    df = get_users()

    if df.empty:
        return None

    hashed = hashlib.sha256(password.encode()).hexdigest()

    user = df[
        (df["Email"].astype(str).str.lower() == email.lower()) &
        (df["Password"] == hashed)
    ]

    if not user.empty:
        return user.iloc[0]["Name"]

    return None


# ---------------------------------
# SESSION MANAGEMENT
# ---------------------------------

if "logged" not in st.session_state:
    st.session_state.logged = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "page" not in st.session_state:
    st.session_state.page = "Home"


# ---------------------------------
# WEBSITE DESIGN
# ---------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #f5f7fc;
}

.main-title {
    background: linear-gradient(120deg,#172554,#4f46e5);
    padding: 35px;
    border-radius: 18px;
    color: white;
    text-align: center;
}

.main-title h1 {
    color: white;
    font-size: 45px;
}

.main-title p {
    color: white;
    font-size: 17px;
}

div.stButton > button {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# SIDEBAR NAVIGATION
# ---------------------------------

st.sidebar.title("📊 TEXTLY")
st.sidebar.caption("Your Text Analytics Platform")

pages = [
    "Home",
    "Dashboard",
    "Text Analysis",
    "Services",
    "Reports",
    "About",
    "Payment"
]

if st.session_state.logged:

    if st.session_state.page == "Home":
        st.session_state.page = "Dashboard"

    if st.session_state.page not in pages:
        st.session_state.page = "Dashboard"

    selected = st.sidebar.radio(
        "Navigation",
        pages,
        index=pages.index(st.session_state.page)
    )

    st.session_state.page = selected

    st.sidebar.success(
        "Logged in as " + str(st.session_state.username)
    )

    if st.sidebar.button("Logout"):
        st.session_state.logged = False
        st.session_state.username = ""
        st.session_state.page = "Home"
        st.rerun()

else:

    selected = st.sidebar.radio(
        "Navigation",
        pages,
        index=0
    )

    st.session_state.page = selected


page = st.session_state.page


# ---------------------------------
# HEADER
# ---------------------------------

st.markdown("""
<div class="main-title">

<h1>TEXTLY</h1>

<p>Turn Words Into Insights.</p>

<p>Your Simple and Smart Text Analytics Platform</p>

</div>
""", unsafe_allow_html=True)

st.write("")


# ---------------------------------
# HOME PAGE
# ---------------------------------

if page == "Home":

    st.header("Welcome to Textly!")

    st.write(
        "Explore the world of text analytics "
        "through our easy-to-use platform."
    )

    tab1, tab2 = st.tabs(["Login", "Sign Up"])

    with tab1:

        st.subheader("Welcome Back!")

        email = st.text_input(
            "Email Address",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login", type="primary"):

            name = check_login(email, password)

            if name:

                st.session_state.logged = True
                st.session_state.username = name
                st.session_state.page = "Dashboard"

                st.rerun()

            else:

                st.error(
                    "Incorrect email or password. "
                    "Please sign up first."
                )

    with tab2:

        st.subheader("Create Your Account")

        name = st.text_input(
            "Full Name",
            key="signup_name"
        )

        new_email = st.text_input(
            "Email Address",
            key="signup_email"
        )

        new_password = st.text_input(
            "Create Password",
            type="password",
            key="signup_password"
        )

        confirm = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )

        if st.button("Create Account", type="primary"):

            if not name.strip() or not new_email.strip():

                st.error("Please enter your name and email.")

            elif not re.match(
                r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
                new_email
            ):

                st.error("Please enter a valid email.")

            elif len(new_password) < 6:

                st.error(
                    "Password must contain at least 6 characters."
                )

            elif new_password != confirm:

                st.error("Passwords do not match.")

            elif register(name.strip(), new_email, new_password):

                st.success(
                    "Account created successfully! "
                    "Please login now."
                )

            else:

                st.error("This email is already registered.")


# ---------------------------------
# DASHBOARD
# ---------------------------------

elif page == "Dashboard":

    if not st.session_state.logged:

        st.warning("Please login to access your dashboard.")

    else:

        st.header("Your Dashboard")

        st.subheader(
            "Welcome, " + str(st.session_state.username) + "!"
        )

        st.write(
            "Welcome to your personal Textly workspace. "
            "Explore the tools available below."
        )

        a, b, c = st.columns(3)

        a.metric("Platform", "Textly")
        b.metric("Analysis Tool", "Available")
        c.metric("Account Status", "Active")

        st.divider()

        st.subheader("Explore Your Workspace")

        x, y = st.columns(2)

        with x:
            st.info("📊 Text Analysis")
            st.write(
                "Analyse words, sentences and text frequency."
            )

        with y:
            st.info("📁 Reports")
            st.write("View your analytics reports section.")

        x, y = st.columns(2)

        with x:
            st.info("⚙️ Services")
            st.write("Explore Textly services.")

        with y:
            st.info("💳 Payments")
            st.write("Visit the payment section.")


# ---------------------------------
# TEXT ANALYSIS
# ---------------------------------

elif page == "Text Analysis":

    if not st.session_state.logged:

        st.warning("Please login first.")

    else:

        st.header("Text Analysis Tool")

        st.write(
            "Enter any paragraph below to calculate "
            "basic text statistics."
        )

        text = st.text_area(
            "Enter or paste your text here",
            height=200,
            placeholder="Start typing your text..."
        )

        if st.button("Analyse Text", type="primary"):

            if text.strip():

                words = re.findall(r"\b[\w']+\b", text)

                sentences = [
                    s for s in re.split(r"[.!?]+", text)
                    if s.strip()
                ]

                st.subheader("Analysis Results")

                a, b, c = st.columns(3)

                a.metric("Word Count", len(words))
                b.metric("Character Count", len(text))
                c.metric("Sentence Count", len(sentences))

                st.divider()

                st.subheader("Most Frequent Words")

                stopwords = {
                    "the", "is", "a", "an", "and",
                    "to", "of", "in", "for", "on",
                    "are", "was", "with", "this", "that"
                }

                frequency = Counter(
                    word.lower()
                    for word in words
                    if word.lower() not in stopwords
                )

                if frequency:

                    result = pd.DataFrame(
                        frequency.most_common(10),
                        columns=["Word", "Frequency"]
                    )

                    st.bar_chart(
                        result.set_index("Word")
                    )

                    st.dataframe(
                        result,
                        use_container_width=True
                    )

                else:

                    st.info("No frequent words found.")

            else:

                st.warning("Please enter some text first.")


# ---------------------------------
# SERVICES
# ---------------------------------

elif page == "Services":

    st.header("Our Services")

    st.write(
        "Textly offers simple tools to understand "
        "and analyse written information."
    )

    st.subheader("What We Offer")

    st.markdown("""
    - **Text Analysis:** Analyse written content.
    - **Word Frequency:** Identify frequently used words.
    - **Text Statistics:** Calculate word and character counts.
    - **Data Visualisation:** Present text insights through charts.
    - **Document Insights:** Understand text patterns.
    """)


# ---------------------------------
# REPORTS
# ---------------------------------

elif page == "Reports":

    st.header("Reports & Insights")

    st.write(
        "This section is designed to display "
        "your text analytics reports."
    )

    st.info(
        "No reports generated yet. "
        "Visit Text Analysis to explore your first analysis."
    )

    st.subheader("Report Categories")

    st.write("1. Word Frequency Report")
    st.write("2. Text Statistics Report")
    st.write("3. Content Analysis Report")


# ---------------------------------
# ABOUT
# ---------------------------------

elif page == "About":

    st.header("About Textly")

    st.write("""
    Textly is a demonstration platform developed
    as part of a Text Analytics assignment.

    Our aim is to make text analysis simple and
    accessible through an interactive website.

    The platform allows users to explore text,
    calculate statistics and understand word patterns.
    """)

    st.subheader("Our Mission")

    st.write(
        "To transform unstructured text into "
        "meaningful and understandable information."
    )

    st.divider()

    st.subheader("Contact Us")

    st.write(
        "Have questions or suggestions? "
        "Contact our team."
    )

    st.markdown(
        f"[📧 Email Textly](mailto:{CONTACT_EMAIL}"
        "?subject=Textly%20Website%20Enquiry)"
    )


# ---------------------------------
# PAYMENT
# ---------------------------------

elif page == "Payment":

    st.header("💳 Textly Payment Portal")

    st.write(
        "Support our platform through a secure online payment."
    )

    st.subheader("Make a Contribution")

    st.metric("Payment Amount", "₹1")

    st.info(
        "Click below to proceed to our Razorpay payment page."
    )

    st.link_button(
        "💳 Pay Now",
        PAYMENT_LINK,
        type="primary",
        width="stretch"
    )

    st.caption(
        "You will be redirected to Razorpay to complete "
        "your payment."
    )

    st.caption(
        "Payment confirmation is handled by Razorpay."
    )


# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.markdown(
    "<center>© 2026 Textly | Text Analytics Platform</center>",
    unsafe_allow_html=True
)


