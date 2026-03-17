import streamlit as st
from matcher import match_resumes
from auth import login, register
import pdfplumber
from docx import Document
import numpy as np
import pandas as pd
from io import BytesIO


# -----------------------
# Page Config
# -----------------------
st.set_page_config(
    page_title="AI Resume Screening",
    layout="wide"
)


# -----------------------
# Custom CSS Styling
# -----------------------
st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#f5f7fb,#e4ecf7);
font-family: 'Segoe UI';
}

h1,h2,h3{
color:#0b2c55;
}

div.stButton > button{
background: linear-gradient(90deg,#004aad,#002f6c);
color:white;
border-radius:8px;
height:42px;
width:200px;
font-weight:600;
border:none;
}

div.stButton > button:hover{
background:#001f4d;
}

.block-container{
padding-top:2rem;
padding-bottom:2rem;
padding-left:3rem;
padding-right:3rem;
}

</style>
""", unsafe_allow_html=True)


# -----------------------
# Session State
# -----------------------
if "user" not in st.session_state:
    st.session_state.user = None

if "page" not in st.session_state:
    st.session_state.page = "login"


# -----------------------
# LOGIN PAGE
# -----------------------
if st.session_state.page == "login":

    col1,col2,col3 = st.columns([1,2,1])

    with col2:

        st.title("AI Resume Screening")

        st.subheader("Recruiter Login")

        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            user = login(email,password)

            if user:
                st.session_state.user = user
                st.session_state.page = "dashboard"
                st.rerun()

            else:
                st.error("Invalid login credentials")

        st.markdown("---")

        if st.button("Create New Account"):
            st.session_state.page = "register"
            st.rerun()


# -----------------------
# REGISTER PAGE
# -----------------------
if st.session_state.page == "register":

    col1,col2,col3 = st.columns([1,2,1])

    with col2:

        st.title("Recruiter Registration")

        name = st.text_input("Company / Recruiter Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Register"):

            if name == "" or email == "" or password == "":
                st.warning("Please fill all fields")

            else:

                success = register(name,email,password)

                if success:
                    st.success("Account created successfully")
                    st.session_state.page = "login"
                    st.rerun()

                else:
                    st.error("Email already registered")

        if st.button("Back to Login"):
            st.session_state.page = "login"
            st.rerun()


# -----------------------
# DASHBOARD
# -----------------------
if st.session_state.page == "dashboard":

    user = st.session_state.user

    st.title(f"Welcome {user['name']}")

    if st.button("Logout"):
        st.session_state.user = None
        st.session_state.page = "login"
        st.rerun()

    st.markdown("---")


    # Job Description
    st.subheader("Create Job Description")

    job_desc = st.text_area(
        "Enter Job Description",
        height=150
    )


    # Resume Upload
    st.subheader("Upload Candidate Resumes")

    uploaded_files = st.file_uploader(
        "Upload multiple resumes (PDF or DOCX)",
        type=["pdf","docx"],
        accept_multiple_files=True
    )


    # -----------------------
    # Match Candidates
    # -----------------------
    if st.button("Match Candidates"):

        if job_desc == "":
            st.warning("Please enter job description")

        elif not uploaded_files:
            st.warning("Upload at least one resume")

        else:

            resumes = []

            # Extract text
            for file in uploaded_files:

                if file.type == "application/pdf":

                    with pdfplumber.open(file) as pdf:

                        text=""

                        for page in pdf.pages:

                            page_text = page.extract_text()

                            if page_text:
                                text += page_text + "\n"

                        resumes.append(text.strip())

                else:

                    doc = Document(file)

                    text = "\n".join([p.text for p in doc.paragraphs])

                    resumes.append(text.strip())


            # -----------------------
            # AI Matching
            # -----------------------
            results = match_resumes(job_desc,resumes)

            # Resume Summary
            for i,r in enumerate(results):
                r["summary"] = " ".join(resumes[i].split()[:30]) + "..."

            scores = [r["score"] for r in results]


            # -----------------------
            # Analytics
            # -----------------------
            st.subheader("Recruiter Analytics")

            col1,col2,col3 = st.columns(3)

            col1.metric("Total Resumes",len(resumes))

            avg_score = round(np.mean(scores)*100,2)

            col2.metric("Average Match Score",f"{avg_score}%")

            best_index = scores.index(max(scores))

            col3.metric("Top Candidate",uploaded_files[best_index].name)

            st.bar_chart([round(s*100,2) for s in scores])


            # -----------------------
            # Candidate Analysis
            # -----------------------
            st.subheader("Candidate Analysis")

            for i,r in enumerate(results):

                score = round(r["score"]*100,2)

                st.markdown("---")

                st.markdown(f"### {uploaded_files[i].name}")

                st.write(f"Match Score: **{score}%**")


                st.write("Matched Skills")

                if r["matched_skills"]:
                    st.success(", ".join(r["matched_skills"]))
                else:
                    st.write("No strong matches")


                st.write("Missing Skills")

                if r["missing_skills"]:
                    st.warning(", ".join(r["missing_skills"]))
                else:
                    st.write("No major gaps")


                st.write("Suggested Interview Questions")

                if r["questions"]:
                    for q in r["questions"]:
                        st.write("•",q)
                else:
                    st.write("No questions generated")


                st.write("Resume Summary")

                st.info(r["summary"])


            # -----------------------
            # Export Excel
            # -----------------------
            st.subheader("Download Candidate Data")

            data=[]

            for i,r in enumerate(results):

                data.append({
                    "Candidate":uploaded_files[i].name,
                    "Match Score":round(r["score"]*100,2),
                    "Matched Skills":", ".join(r["matched_skills"]),
                    "Missing Skills":", ".join(r["missing_skills"]),
                    "Resume Summary":r["summary"]
                })

            df = pd.DataFrame(data)

            output = BytesIO()

            with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
                df.to_excel(writer,index=False,sheet_name="Candidates")

            st.download_button(
                "Download Excel Report",
                data=output.getvalue(),
                file_name="candidate_analysis.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )