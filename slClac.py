import streamlit as st

st.markdown("<h1 style='text-align: center; color: #EFEFEF;'>Calculator</h1>", unsafe_allow_html=True)


container=st.container(height=(50),border=True)

def calculator():

    if 'expression' not in st.session_state:
        st.session_state.expression = ""
    expression = st.empty()
    display = st.empty()

    def update_display(keys):
        st.session_state.expression += str(keys)
        container.write(st.session_state.expression)


    def clear_display():
        st.session_state.expression = ""
        container.write(" ")
    def clear_one():
        st.session_state.expression= st.session_state.expression[:-1]
        container.write(st.session_state.expression)
    col1, col2, col3,col4 = st.columns(4)

    with col1:
        if st.button("7"):
            update_display(7)
        if st.button("4"):
            update_display(4)
        if st.button("1"):
            update_display(1)
        if st.button("."):
            update_display(".")



    with col2:
        if st.button("8"):
            update_display(8)
        if st.button("5"):
            update_display(5)
        if st.button("2"):
            update_display(2)
        if st.button("0"):
          update_display(0)
        if st.button("AC"):
           clear_display()


    with col3:
        if st.button("9"):
            update_display(9)
        if st.button("6"):
            update_display(6)
        if st.button("3"):
           update_display(3)
        if st.button("%"):
            update_display("%")
        if st.button("C"):
          clear_one()


    with col4:
        if st.button("÷"):
            update_display("/")
        if st.button("×"):
            update_display("*")
        if st.button("−"):
            update_display("-")
        if st.button("+"):
            update_display("+")
        if st.button("√"):

            update_display("**")

    with col1:
       if st.button("="):
         try:
            result = eval(st.session_state.expression)
            container.write( result )
         except ZeroDivisionError:
            container.write("Error: Zero division")
         except:
            container.write("Error: Input Values First ")

    st.markdown('''
        <style>
            body {
                background-color: #1E1E1E;
                color: #EFEFEF;
            }
            .stButton>button {
                background-color: #333333;
                color: #EFEFEF;
                border: 1px solid #555555;
                border-radius: 12px;
                height: 3em;
                width: 100%;
            }
            .stButton>button:hover {
                background-color: #555555;
                color: #EFEFEF;
            }
            .st-emotion-cache-ocqkz7.e1f1d6gn5 {
                border: 1px solid #555555;
                border-radius: 12px;
                background-color: #333333;
                padding: 1rem;
                font-size: 24px;
                text-align: right;
            }
        </style>
    ''', unsafe_allow_html=True)

calculator()
