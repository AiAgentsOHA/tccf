import streamlit as st

def main():
    st.set_page_config(
        page_title="TCCF Bold Ideas | Executive Portfolio Review",
        page_icon="🏛️",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    # Hide Streamlit's default elements
    hide_streamlit_style = """
        <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        </style>
    """
    st.markdown(hide_streamlit_style, unsafe_allow_html=True)
    
    # Load the HTML file
    with open("TCCF_Dashboard_Glass.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    
    # Render the HTML
    st.components.v1.html(html_content, width=None, height=1000, scrolling=True)

if __name__ == "__main__":
    main()
