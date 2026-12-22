import streamlit as st

st.set_page_config(page_title="Resolve concept", layout="centered")
st.title("Clear your overdue, your way")
st.caption("A student concept using made up data. Not an official Oolka product.")

ACCOUNTS = {
    "Personal loan from Sample Finance, 45 days late": 12000,
    "Credit card from Demo Bank, 32 days late": 6500,
}

name = st.radio("Which account do you want to sort out?", list(ACCOUNTS))
due = ACCOUNTS[name]
st.metric("Amount overdue", f"Rs {due:,}")

budget = st.slider("What can you pay each month?", 1000, due, min(4000, due), 500)
months = -(-due // budget)

options = ["Pay in full today"]
if 1 < months <= 6:
    options.append(f"Pay in {months} monthly parts")
options.append("Ask the lender about settlement")
options.append("This amount looks wrong")
choice = st.radio("Choose a path", options)

if months > 6:
    st.info("This budget needs more than six months. Raise it to see a parts plan.")

notes = {
    "Pay in full today": "Your account can be marked as paid once the lender confirms.",
    "Ask the lender about settlement": "A settled account can hurt your credit record more than full payment.",
    "This amount looks wrong": "We would raise a dispute before asking you to pay.",
}
st.write(notes.get(choice, f"About Rs {-(-due // months):,} a month, if the lender agrees."))

slot = st.selectbox("Best time to contact you", ["Morning", "Afternoon", "Early evening"])
agree = st.checkbox("I agree to share this choice with the lender. Oolka may earn a fee from them.")

if st.button("Send my request", disabled=not agree):
    st.success(f"Demo request saved. {choice}. Contact time {slot.lower()}. Nothing was sent.")
