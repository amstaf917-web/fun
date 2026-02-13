import streamlit as st

st.title("🤖 Procrastination Buddy 9000")

# Input widget
user_name = st.text_input("What is your name, human?")
task = st.text_input("What should you be doing right now?")

if user_name and task:
    st.write(f"Hello {user_name}, you should definitely be doing **{task}**.")
    
    # Funny interactive slider
    st.write("How motivated are you?")
    motivation = st.slider("Motivation Level", 0, 100, 50)
    
    if motivation < 30:
        st.warning("That low? Just close this tab and go work!")
    elif 30 <= motivation < 70:
        st.info("Okay, you're trying. Maybe start in 5 minutes?")
    else:
        st.success("High motivation? Don't waste it here, go do it!")

    # A button that makes the user feel guilty
    if st.button("Click for encouragement"):
        st.balloons()
        st.error(f"Stop looking at balloons! Go do {task}!")
