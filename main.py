import utils.clients
import utils.http_session
import utils.transport
import utils.session
import streamlit as st
import re  # to get patterns to verify or examine the password

st.set_page_config(page_title="password Strength Checker", page_icon="🔐")

st.title("Password Strength Checker 🔐")
st.markdown(
    """## Welcome To The Ultimate Password Strength Checker 🚀
use this tool to check the strength of your password and make sure it's secure enough to protect your accounts from hackers 🕵️‍♂️
 here you can get simple tips to make your password **Super Strong** 💪"""
)


password = st.text_input("Enter Your Password Here", type="password")

suggestions = []

score = 0

splitpassw = password.split(" ")
trimpassw = "".join(splitpassw).strip()
if trimpassw:
    # lenght of password
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("❌ Password should be at least 8 characters long")
    # uppercase & lower case
    if re.search(r"[A-Z]", password) and re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append(
            "❌ Password should contain both uppercase and lowercase letters"
        )
    # numbers
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("❌ Password should contain at least one number")

    if re.search(r"\W", password):
        score += 1
    else:
        suggestions.append(
            "❌ Password should contain at least one special character (! @ # $ % ^ & * ( ) - _ + = [ ] { } | \ : ; < > , . ? / ~ )"
        )

    if st.button("Check Password"):
        if score == 4:
            st.title("Strength:")
            st.success("✅ Strong Password - Your Password is Super Strong 💪")
            st.balloons()
        elif score == 3:
            st.title("Strength:")
            st.warning("⚠️ Moderate Password - Consider adding more security features")
            st.title("Suggestions:")
            for suggestion in suggestions:
                st.info(suggestion)
            st.markdown(
                "[Generate a stronger password ➡️](https://aliyan-password-generator.streamlit.app/)"
            )
        else:
            st.title("Strength:")
            st.error("❌ Weak Password - Improve it using the suggestions below")
            st.title("Suggestions:")
            for suggestion in suggestions:
                st.info(suggestion)
            st.markdown(
                "[Generate a stronger password ➡️](https://aliyan-password-generator.streamlit.app/)"
            )

else:
    st.info("Please Enter Password to get started")
    st.markdown(
        "[Generate a stronger password ➡️](https://aliyan-password-generator.streamlit.app/)"
    )
