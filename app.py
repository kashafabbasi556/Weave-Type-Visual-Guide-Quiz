import streamlit as st

st.set_page_config(page_title="Weave Type Visual Guide & Quiz", page_icon="🧵")
st.title("🧵 Weave Type Visual Guide & Quiz")
st.write("Learn Plain, Twill & Satin Weaves + Take a 5-Question Quiz | Roll No: 25TE020 | Name: Kashaf")

# --- Tabs ---
tab1, tab2 = st.tabs(["📖 Visual Guide", "📝 5-Question Quiz"])

with tab1:
    st.header("1. Select Weave Type")
    weave = st.selectbox("Choose Weave", ["Plain Weave", "Twill Weave", "Satin Weave"])

    weaves = {
        "Plain Weave": {
            "Pattern": "1 Up - 1 Down (Over 1, Under 1)",
            "Look": "Simple criss-cross, same on both sides",
            "Properties": "Strong, Durable, Less stretch, Wrinkles easily",
            "Common Fabrics": "Cotton Lawn, Muslin, Poplin, Chiffon",
            "Use": "Shirts, Bedsheets, Dupatta"
        },
        "Twill Weave": {
            "Pattern": "2 Up - 1 Down (Diagonal Line)",
            "Look": "Diagonal lines on fabric surface",
            "Properties": "Stronger than Plain, More drape, Less wrinkles, Hides stains",
            "Common Fabrics": "Denim, Gabardine, Drill, Khaki",
            "Use": "Jeans, Pants, Uniforms, Jackets"
        },
        "Satin Weave": {
            "Pattern": "4 Up - 1 Down (Long floats)",
            "Look": "Smooth, Shiny, Slippery surface",
            "Properties": "Very soft, Lustrous, Less durable, Snags easily",
            "Common Fabrics": "Satin, Sateen, Velvet (base)",
            "Use": "Bridal wear, Saree, Lining, Evening dresses"
        }
    }

    d = weaves[weave]
    col1, col2 = st.columns(2)
    col1.metric("🧶 PATTERN", d["Pattern"])
    col2.metric("👀 LOOK", d["Look"])
    st.success(f"**Properties:** {d['Properties']}")
    st.info(f"**Common Fabrics:** {d['Common Fabrics']}")
    st.write(f"**End Use:** {d['Use']}")

    st.markdown("---")
    st.subheader("⚡ Quick Comparison")
    st.table({
        "Weave": ["Plain", "Twill", "Satin"],
        "Strength": ["Good", "Very Good", "Low"],
        "Shine": ["Matt / Dull", "Medium", "High Shine"],
        "Wrinkle": ["More", "Less", "Medium"]
    })

with tab2:
    st.header("Test Your Knowledge - 5 Questions")
    st.write("Har sawal ka 1 jawab select karo, phir Submit dabao.")

    q1 = st.radio("Q1. Jeans kis weave se banti hai?", ["Plain", "Twill", "Satin"])
    q2 = st.radio("Q2. Kaunsi weave sab se zyada shiny hoti hai?", ["Plain", "Twill", "Satin"])
    q3 = st.radio("Q3. Plain weave ka pattern kya hai?", ["1 Up - 1 Down", "2 Up - 1 Down", "4 Up - 1 Down"])
    q4 = st.radio("Q4. Bedsheet / Lawn zyada tar kis weave ki hoti hai?", ["Plain", "Twill", "Satin"])
    q5 = st.radio("Q5. Diagonal line kis weave ki pehchan hai?", ["Plain", "Twill", "Satin"])

    if st.button("Submit Quiz"):
        answers = {"q1": "Twill", "q2": "Satin", "q3": "1 Up - 1 Down", "q4": "Plain", "q5": "Twill"}
        user = {"q1": q1, "q2": q2, "q3": q3, "q4": q4, "q5": q5}
        score = sum(1 for k in answers if answers[k] == user[k])
        st.success(f"Kashaf - Your Score: {score} / 5")
        if score == 5:
            st.balloons()
            st.write("Excellent! Tumhe teeno weaves achi tarah aati hain. 🎉")
        elif score >= 3:
            st.write("Good! Thodi si revision aur kar lo, Guide wala tab dobara dekho.")
        else:
            st.write("Koi baat nahi, Guide wala tab dobara parh kar quiz phir se try karo.")

st.markdown("---")
st.subheader("⚠️ Responsible AI & Limitations Note")
st.write("This app uses standard textbook weave definitions, not lab testing. Actual fabric properties may vary by yarn, count, finish and blend. This tool is for learning purpose only and may not be 100% accurate for complex / fancy weaves. Do not use for commercial fabric specification without expert verification.")
st.caption("Course: AI234 | Student: Kashaf | Roll No: 25TE020 | Weave Type Visual Guide & Quiz")
