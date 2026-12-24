import streamlit as st

st.title("University Student Hub")
st.write("Past papers, notes, revision and tests in one place")

menu = st.sidebar.selectbox("Menu", ["Home", "Past Papers", "Notes", "Revision", "Tests"])

if menu == "Home":
    st.header("Welcome")
    st.write("Choose from the menu on the left")
    st.write("📄 Past Papers")
    st.write("📚 Notes")
    st.write("✏️ Revision")
    st.write("📝 Tests")

elif menu == "Past Papers":
    st.header("Past Papers")
    unit = st.selectbox("Choose unit", ["Programming", "Mathematics", "Database", "Networking"])
    year = st.selectbox("Choose year", ["2025", "2024", "2023", "2022"])
    st.write(f"{unit} past paper - {year}")
    with open("SMA 103 TAKEAWAY CAT.pdf", "rb") as f:
        st.download_button("Download SMA 103 CAT", f, file_name="SMA 103 TAKEAWAY CAT.pdf")

elif menu == "Notes":
    st.header("Notes")
    unit = st.selectbox("Choose unit", ["Programming", "Mathematics", "Database", "Networking"])
    st.write(f"Notes for {unit}")
    st.write("Topic 1: Introduction")
    st.write("Topic 2: Main concepts")
    st.write("Topic 3: Examples")
    st.button("Download Notes")

elif menu == "Revision":
    st.header("Revision")
    st.write("Revise topic by topic")
    topic = st.selectbox("Choose topic", ["Variables", "Loops", "Functions", "Arrays"])
    st.write(f"You are revising: {topic}")
    st.write("Read the short notes, then do a test")

elif menu == "Tests":
    st.header("Tests")
    st.write("Question 1: What does CPU stand for?")
    answer = st.radio("Choose answer", ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility"])
    if st.button("Check Answer"):
        if answer == "Central Processing Unit":
            st.success("Correct!")
        else:
            st.error("Wrong, try again")



