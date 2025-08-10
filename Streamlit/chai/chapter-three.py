import streamlit as st
st.title("Chai taste poll")
col1,col2 = st.columns(2)
with col1:
    st.header("Masala Chai")
    st.image("https://tse3.mm.bing.net/th/id/OIP.PozR_5HGlNvi5KzZ6cRARwAAAA?cb=thfc1&rs=1&pid=ImgDetMain&o=7&rm=3",width=300)
    vote1 = st.button("Vote Masala Chai")
with col2:
    st.header("Adrak Chai")
    st.image("https://tse3.mm.bing.net/th/id/OIP.rClyfJtnvB01iLEX7onLTwHaID?cb=thfc1&rs=1&pid=ImgDetMain&o=7&rm=3",width = 300)
    vote2 = st.button("Vote Adrak Chai")

if vote1:
    st.success("Thank you for voting for Masala Chai!")
elif vote2:
    st.success("Thank you for voting for Adrak Chai!")
name  = st.sidebar.text_input("Enter your name")
tea = st.sidebar.selectbox("Select your favorite tea", ["Masala Chai", "Adrak Chai", "Kesar Chai"])
st.write(f"Hello {name}, you have selected {tea} as your favorite tea!")

with st.expander("Show chai making instructions"):
    st.write("""
    1. Boil water in a pan.
    2. Add tea leaves and let it simmer.
    3. Add milk and sugar to taste.
    4. Strain the tea into a cup.
    5. Enjoy your cup of chai!
    """)
st.markdown('## Welcome to Chai App')
st.markdown('> Blockquote , this is a simple chai app to vote for your favorite chai and learn how to make it.')