import streamlit as st
import requests
import pandas as pd

BASE_URL ="https://user-authentication-api-n85d.onrender.com"

st.title("User Management System")

menu = st.sidebar.selectbox(
    "Navigation",
    ["Register", "Login", "View Users", "Delete User"]
)

# ---------------- REGISTER ----------------
if menu == "Register":

    st.header("Register User")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register"):

        if not name or not email or not password:
            st.error("All fields are required")

        else:
            response = requests.post(
                f"{BASE_URL}/register",
                params={
                    "name": name,
                    "email": email,
                    "password": password
                }
            )

            if response.status_code == 200:
                st.success("User registered successfully")
                st.json(response.json())
            else:
                st.error(response.text)


# ---------------- LOGIN ----------------
elif menu == "Login":

    st.header("Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        response = requests.post(
            f"{BASE_URL}/login",
            params={
                "email": email,
                "password": password
            }
        )

        if response.status_code == 200:

            data = response.json()

            # store token
            st.session_state["token"] = data["token"]

            st.success("Login successful")
            st.json(data)

        else:
            st.error(response.text)


# ---------------- VIEW USERS ----------------
elif menu == "View Users":

    st.header("All Users")

    token = st.session_state.get("token")

    if not token:
        st.error("Please login first")
        st.stop()

    if st.button("Load Users"):

        headers = {
            "Authorization": f"Bearer {token}"
        }

        response = requests.get(
            f"{BASE_URL}/users",
            headers=headers
        )

        if response.status_code == 200:

            users = response.json()

            if users:
                df = pd.DataFrame(users, columns=["ID", "Name", "Email", "Password"])
                df = df.drop(columns=["Password"])

                st.dataframe(df, use_container_width=True)

            else:
                st.info("No users found")

        else:
            st.error(response.text)


# ---------------- DELETE USER ----------------
elif menu == "Delete User":

    st.header("Delete User")

    token = st.session_state.get("token")

    if not token:
        st.error("Please login first")
        st.stop()

    user_id = int(st.number_input("User ID", min_value=1))

    if st.button("Delete"):

        headers = {
            "Authorization": f"Bearer {token}"
        }

        response = requests.delete(
            f"{BASE_URL}/users/{user_id}",
            headers=headers
        )

        if response.status_code == 200:
            st.success("User deleted successfully")
            st.json(response.json())
        else:
            st.error(response.text)
