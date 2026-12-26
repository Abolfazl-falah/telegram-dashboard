import streamlit as st
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime

# ==============================
# Page Configuration
# ==============================

st.set_page_config(
    page_title="Telegram Dashboard",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

sns.set_theme(style="darkgrid")

# ==============================
# Custom CSS
# ==============================

st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }

    [data-testid="stSidebar"] {
        background-color: #161b26;
    }

    .main-title {
        font-size: 42px;
        font-weight: 800;
        color: #29b6f6;
        text-align: center;
        padding: 10px;
    }

    .subtitle {
        text-align: center;
        color: #aab4c3;
        font-size: 16px;
        margin-bottom: 30px;
    }

    .section-title {
        font-size: 24px;
        font-weight: bold;
        color: #29b6f6;
        margin-top: 20px;
        margin-bottom: 15px;
    }

    div[data-testid="stMetric"] {
        background-color: #1c2533;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #293548;
    }

    div[data-testid="stMetricLabel"] {
        color: #aab4c3;
    }

    .footer {
        text-align: center;
        color: gray;
        padding: 25px;
        font-size: 13px;
    }

    div.stButton > button {
        border-radius: 8px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


# ==============================
# Sidebar - Authentication
# ==============================

st.sidebar.title("📱 Telegram Dashboard")
st.sidebar.caption("Welcome to your control panel")

st.sidebar.divider()

Login_opsion = st.sidebar.radio(
    "🔐 Authentication",
    ("Login", "Signup")
)

if Login_opsion == "Login":

    with st.sidebar.form("Login"):

        st.subheader("🫆 Login Here")

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        remember = st.checkbox("Remember me")

        submitted = st.form_submit_button(
            "Login",
            use_container_width=True
        )

        if submitted:

            if username and password:
                st.sidebar.success("Login form submitted!")
            else:
                st.sidebar.error("Please fill in all fields.")

else:

    with st.sidebar.form("Signup"):

        st.subheader("🫆 Create Account")

        username = st.text_input("Username")

        email = st.text_input("Email")

        password = st.text_input(
            "Password",
            type="password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Create Account",
            use_container_width=True
        )

        if submitted:

            if not username or not email or not password:
                st.sidebar.error("Please complete all fields.")

            elif password != confirm_password:
                st.sidebar.error("Passwords do not match.")

            else:
                st.sidebar.success("Signup form submitted!")


st.sidebar.divider()

# Sidebar Navigation

st.sidebar.subheader("🧭 Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Dashboard",
        "Analytics",
        "User Profile",
        "Settings"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "📊 Telegram Dashboard\n\n"
    "Manage your community and monitor your statistics."
)


# ==============================
# Header / Banner
# ==============================

st.image(
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ59nGnHD9xZf0BAx3h5TyGqNbLD77x5VipyJZE7H8PWQ&s=10",
    use_container_width=True
)

st.markdown(
    '<div class="main-title">⚡ Telegram Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Monitor, Analyze and Manage Your Community</div>',
    unsafe_allow_html=True
)

st.divider()


# ==============================
# Dashboard Page
# ==============================

if page == "Dashboard":

    st.markdown(
        '<div class="section-title">📊 Dashboard Overview</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    )

    # Metrics

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        label="🥳 Telegram Members",
        value="4,000",
        delta="+100"
    )

    col2.metric(
        label="🌐 Website Members",
        value="2,000",
        delta="+10"
    )

    col3.metric(
        label="💬 Total Messages",
        value="12,450",
        delta="+320"
    )

    col4.metric(
        label="🟢 Active Users",
        value="1,850",
        delta="+85"
    )

    st.divider()

    # Additional Metrics

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "📈 Growth Rate",
        "8.5%",
        "+1.2%"
    )

    col2.metric(
        "👥 New Members Today",
        "125",
        "+15"
    )

    col3.metric(
        "📨 Messages Today",
        "850",
        "+120"
    )

    st.divider()

    # Statistics

    st.markdown(
        '<div class="section-title">📉 Statistics</div>',
        unsafe_allow_html=True
    )

    tab1, tab2, tab3 = st.tabs(
        [
            "Member Activity",
            "Growth Analysis",
            "Message Statistics"
        ]
    )

    with tab1:

        st.subheader("Member Activity Distribution")

        fig, ax = plt.subplots(figsize=(10, 4))

        data = np.random.randn(500)

        sns.histplot(
            data,
            bins=30,
            kde=True,
            ax=ax
        )

        ax.set_title("User Activity Distribution")
        ax.set_xlabel("Activity")
        ax.set_ylabel("Frequency")

        st.pyplot(fig)
        plt.close(fig)

    with tab2:

        st.subheader("Community Growth")

        dates = pd.date_range(
            start="2026-01-01",
            periods=12,
            freq="MS"
        )

        members = [
            2500, 2650, 2800, 2950,
            3100, 3250, 3400, 3550,
            3700, 3800, 3900, 4000
        ]

        growth_df = pd.DataFrame({
            "Month": dates,
            "Members": members
        })

        st.line_chart(
            growth_df.set_index("Month"),
            use_container_width=True
        )

    with tab3:

        st.subheader("Message Statistics")

        message_data = pd.DataFrame({
            "Category": [
                "Text Messages",
                "Photos",
                "Videos",
                "Documents",
                "Voice Messages"
            ],
            "Count": [
                5000,
                2500,
                1800,
                1200,
                1950
            ]
        })

        fig, ax = plt.subplots(figsize=(10, 4))

        sns.barplot(
            data=message_data,
            x="Category",
            y="Count",
            ax=ax
        )

        ax.set_title("Messages by Category")

        st.pyplot(fig)
        plt.close(fig)

    st.divider()

    # Recent Activity

    st.markdown(
        '<div class="section-title">🕒 Recent Activity</div>',
        unsafe_allow_html=True
    )

    activity_data = pd.DataFrame({
        "User": [
            "Alex",
            "John",
            "Sarah",
            "Michael",
            "Emma"
        ],
        "Activity": [
            "Joined Telegram Group",
            "Sent a Message",
            "Updated Profile",
            "Shared a Photo",
            "Joined Telegram Group"
        ],
        "Status": [
            "🟢 Active",
            "🟢 Active",
            "🟡 Pending",
            "🟢 Active",
            "🟢 Active"
        ]
    })

    st.dataframe(
        activity_data,
        use_container_width=True,
        hide_index=True
    )


# ==============================
# Analytics Page
# ==============================

elif page == "Analytics":

    st.title("📈 Analytics")

    st.write(
        "Analyze your Telegram community performance."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Total Members",
            "4,000",
            "+100"
        )

        st.metric(
            "Average Daily Growth",
            "35",
            "+5"
        )

    with col2:

        st.metric(
            "Engagement Rate",
            "72%",
            "+4%"
        )

        st.metric(
            "Total Messages",
            "12,450",
            "+320"
        )

    st.divider()

    st.subheader("📊 Custom Data Analysis")

    number = st.slider(
        "Select number of data points",
        min_value=100,
        max_value=2000,
        value=500,
        step=100
    )

    data = np.random.randn(number)

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.histplot(
        data,
        kde=True,
        ax=ax
    )

    ax.set_title("Data Distribution")

    st.pyplot(fig)
    plt.close(fig)

    st.subheader("📋 Statistical Summary")

    df = pd.DataFrame({
        "Activity": data
    })

    st.dataframe(
        df.describe(),
        use_container_width=True
    )


# ==============================
# User Profile Page
# ==============================

elif page == "User Profile":

    st.title("😉 User Profile")

    st.write(
        "Manage your personal information and profile settings."
    )

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input(
            "Full Name",
            placeholder="Enter your name"
        )

        username = st.text_input(
            "Username",
            placeholder="@username"
        )

        email = st.text_input(
            "Email Address",
            placeholder="example@email.com"
        )

    with col2:

        location = st.text_input(
            "Location",
            placeholder="Enter your location"
        )

        phone = st.text_input(
            "Phone Number",
            placeholder="+123456789"
        )

        website = st.text_input(
            "Website",
            placeholder="https://example.com"
        )

    st.divider()

    st.subheader("⚙️ Profile Preferences")

    enable = st.toggle(
        "Activate Camera Feature"
    )

    if enable:

        st.success("Camera feature activated!")

    picture = st.camera_input(
        "📸 Take a Profile Picture",
        disabled=not enable
    )

    if picture:

        st.image(
            picture,
            caption="Your Profile Picture",
            width=300
        )

    st.divider()

    if st.button(
        "💾 Save Profile",
        use_container_width=True
    ):

        st.success("Profile information submitted successfully!")


# ==============================
# Settings Page
# ==============================

elif page == "Settings":

    st.title("⚙️ Settings")

    st.write(
        "Customize your dashboard experience."
    )

    st.subheader("🔔 Notifications")

    notifications = st.toggle(
        "Enable Notifications",
        value=True
    )

    email_notifications = st.toggle(
        "Email Notifications",
        value=False
    )

    st.divider()

    st.subheader("🎨 Appearance")

    theme = st.selectbox(
        "Dashboard Theme",
        [
            "Dark",
            "Light",
            "System Default"
        ]
    )

    language = st.selectbox(
        "Language",
        [
            "English",
            "Persian",
            "German"
        ]
    )

    st.divider()

    st.subheader("🔒 Privacy")

    privacy = st.checkbox(
        "Keep my profile private"
    )

    two_factor = st.checkbox(
        "Enable Two-Factor Authentication"
    )

    st.divider()

    if st.button(
        "💾 Save Settings",
        use_container_width=True
    ):

        st.success("Settings saved successfully!")


# ==============================
# Footer
# ==============================

st.divider()

st.markdown("""
<div class="footer">
    <h4>📱 Telegram Dashboard</h4>
    <p>Built with Python, Streamlit, Django, NumPy and Seaborn</p>
    <p>© 2026 Telegram Dashboard. All Rights Reserved.</p>
</div>
""", unsafe_allow_html=True)