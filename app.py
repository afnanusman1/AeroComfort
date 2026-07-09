import streamlit as st
import pickle
import numpy as np
import base64
from pathlib import Path

BASE_DIR=Path(__file__).resolve().parent

# Helper to load image assets as base64 for inline HTML styling
def load_asset(path):
    asset_path=BASE_DIR / path
    try:
        with open(asset_path,"rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return None


def main():
    # App setup and page configuration
    st.set_page_config(page_title="Feedback Form",page_icon="✈️",layout="wide")
    st.session_state.setdefault("show_popup", False)

    # Load background and logo assets
    bg=load_asset("aeroplane.jpg")
    logo=load_asset("Falcon Air Logo.png")

    # Custom styling for the Streamlit page
    logo_html=(
        f'<img src="data:image/png;base64,{logo}" alt="Falcon Air logo">'
        if logo else '<div class="logo-fallback">Falcon Air</div>'
    )

    st.markdown(
        f"""
        <style>
            :root {{
                --bg: #050b16;
                --panel: rgba(7,16,31,0.83);
                --panel-strong: rgba(10,24,47,0.96);
                --border: rgba(255,255,255,0.12);
                --text: #f4f7ff;
                --muted: #b6c2da;
                --accent: #5f7cff;
                --accent-2: #7de2c5;
                --gold: #ffcf5c;
            }}

            header {{ visibility: hidden; }}
            .block-container {{
                padding-top: 0.6rem;
                padding-bottom: 3.5rem;
                max-width: 1400px;
            }}

            .stApp {{
                background:
                    linear-gradient(135deg,rgba(2,8,23,0.78),rgba(5,15,31,0.9)),
                    url("data:image/jpg;base64,{bg}");
                background-size: cover;
                background-position: center;
                background-repeat: no-repeat;
            }}

            .page-shell {{
                display: flex;
                flex-direction: column;
                gap: 1.2rem;
            }}

            .topbar {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 1rem 1.2rem;
                border: 1px solid var(--border);
                border-radius: 20px;
                background: linear-gradient(135deg,rgba(8,20,38,0.95),rgba(12,27,51,0.95));
                box-shadow: 0 14px 30px rgba(0,0,0,0.28);
            }}

            .topbar-brand {{
                display: flex;
                align-items: center;
                gap: 0.9rem;
            }}

            .topbar-brand img,
            .logo-fallback {{
                height: 72px;
                width: auto;
                display: block;
                border-radius: 14px;
            }}

            .logo-fallback {{
                display: inline-flex;
                align-items: center;
                justify-content: center;
                padding: 0 1rem;
                background: rgba(255,255,255,0.14);
                color: var(--text);
                font-weight: 700;
                letter-spacing: 0.04em;
            }}

            .topbar-copy h3 {{
                margin: 0;
                color: var(--text);
                font-size: 1.4rem;
                font-weight: 700;
            }}

            .form-card {{
                padding: 1.2rem;
                border-radius: 24px;
                background: linear-gradient(135deg,rgba(8,17,34,0.95),rgba(13,24,44,0.95));
                border: 1px solid var(--border);
                box-shadow: 0 20px 45px rgba(0,0,0,0.28);
            }}

            .section-title {{
                display: flex;
                align-items: center;
                justify-content: space-between;
                margin: 0.3rem 0 0.8rem;
                color: var(--text);
                font-size: 1rem;
                font-weight: 700;
                letter-spacing: 0.02em;
            }}

            .section-subtitle {{
                color: var(--muted);
                font-size: 0.92rem;
                margin-bottom: 0.9rem;
            }}

            div[data-testid="stTextInput"] label,
            div[data-testid="stSelectbox"] label,
            div[data-testid="stNumberInput"] label,
            div[data-testid="stRadio"] label {{
                color: #dfe7ff;
                font-weight: 600;
                font-size: 0.95rem;
            }}

            div[data-testid="stTextInput"] input,
            div[data-testid="stSelectbox"] div[data-baseweb="select"] > div,
            div[data-testid="stNumberInput"] input {{
                border-radius: 14px;
                border: 1px solid rgba(255,255,255,0.15);
                background: rgba(255,255,255,0.06);
                color: var(--text);
                transition: all 0.2s ease;
            }}

            div[data-testid="stTextInput"] input:focus,
            div[data-testid="stNumberInput"] input:focus,
            div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus {{
                border-color: rgba(95,124,255,0.9);
                box-shadow: 0 0 0 3px rgba(95,124,255,0.18);
            }}

            div[data-testid="stRadio"] > div {{
                gap: 0.55rem;
            }}

            div.stButton > button {{
                width: 780px !important;
                max-width: 100% !important;
                min-width: 320px;
                height: 62px;
                font-size: 1.06rem;
                font-weight: 700;
                letter-spacing: 0.03em;
                background: linear-gradient(135deg, #0f2a4a, #183b63);
                color: white;
                border-radius: 14px;
                border: none;
                box-shadow: 0 10px 22px rgba(4,16,33,0.28);
                transition: all 0.2s ease;
            }}

            div.stButton > button:hover {{
                transform: translateY(-2px);
                box-shadow: 0 14px 26px rgba(4,16,33,0.35);
                background: white;
                color: #183b63;
            }}

            div.stButton {{
                display: flex;
                justify-content: center;
                margin-top: 1.2rem;
            }}

            .stDialog div.stButton > button {{
                width: 900px;
                height: 56px;
                font-size: 1rem;
            }}

            @media (max-width: 640px) {{
                .topbar {{ flex-direction: column; align-items: flex-start; gap: 0.75rem; }}
            }}
        </style>

        <div class="page-shell">
            <div class="topbar">
                <div class="topbar-brand">
                    {logo_html}
                    <div class="topbar-copy">
                        <h2>Feedback Form</h2>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Header spacing and traveler profile section
    st.markdown("<div style='height: 1rem;'></div>",unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Traveler profile</div>",unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Please share the passenger details below to complete the " \
                "satisfaction form.</div>",unsafe_allow_html=True)

    # Passenger information inputs
    col1,col2=st.columns([0.5,2.5],gap="large")
    with col1:
        Prefix=st.selectbox("Prefix",["Mr.","Ms.","Mrs.","Dr."])
    with col2:
        Full_Name=st.text_input("Full Name",placeholder="Type here")

    col3,col4=st.columns(2,gap="large")
    with col3:
        Age=st.number_input("Age",step=1,value=None,placeholder="Type here")
    with col4:
        Email=st.text_input("Email ID",placeholder="Type here")

    col5,col6=st.columns(2,gap="large")
    with col5:
        Flight_No=st.selectbox("Flight Number",["FA-000"+str(i) for i in range(1,51)])
    with col6:
        Customer_Type=st.selectbox("Customer Type",["First-time","Returning"])

    col7,col8=st.columns(2,gap="large")
    with col7:
        Type_of_Travel=st.selectbox("Type of Travel",["Personal","Business"])
    with col8:
        Class=st.selectbox("Class",["Economy","Economy Plus","Business"])

    col9,col10=st.columns(2,gap="large")
    with col9:
        Flight_Distance=st.number_input("Flight Distance",step=1,value=None,placeholder="Type here")
    with col10:
        st.empty()

    # Service experience section
    st.markdown("<div class='section-title' style='margin-top: 1.2rem;'>Service experience</div>",
                unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Rate the airline services to complete the satisfaction form.</div>",
                unsafe_allow_html=True)

    # Rating inputs for each service category
    rating=[i for i in range(6)]
    rating_cols=st.columns(2,gap="large")
    with rating_cols[0]:
        Ease_of_Online_Booking=st.radio("Ease of Online Booking",rating,horizontal=True)
        Online_Boarding=st.radio("Online Boarding",rating,horizontal=True)
        Seat_Comfort=st.radio("Seat Comfort",rating,horizontal=True)
        Cleanliness=st.radio("Cleanliness",rating,horizontal=True)
        In_flight_Service=st.radio("In-flight Service",rating,horizontal=True)
        In_flight_Entertainment=st.radio("In-flight Entertainment",rating,horizontal=True)
    with rating_cols[1]:
        Check_in_Service=st.radio("Check-in Service",rating,horizontal=True)
        On_board_Service=st.radio("On-board Service",rating,horizontal=True)
        Leg_Room_Service=st.radio("Leg Room Service",rating,horizontal=True)
        Food_and_Drink=st.radio("Food and Drink",rating,horizontal=True)
        In_flight_Wifi_Service=st.radio("In-flight Wifi Service",rating,horizontal=True)
        Baggage_Handling=st.radio("Baggage Handling",rating,horizontal=True)

    # Load trained model and encoder
    model=pickle.load(open("model.sav","rb"))
    ohe=pickle.load(open("ohe.sav","rb"))

    # Submit button
    col_submit_1,col_submit_2,col_submit_3=st.columns([1.05,2.2,1])
    with col_submit_2:
        pred=st.button("SUBMIT")

    # Prediction workflow when submit is clicked
    if pred:
        if Class=="Economy":
            Class=1
        elif Class=="Economy Plus":
            Class=2
        else:
            Class=3

        data=[Age,Customer_Type,Type_of_Travel,Class,Flight_Distance,Ease_of_Online_Booking,Check_in_Service,
              Online_Boarding,On_board_Service,Seat_Comfort,Leg_Room_Service,Cleanliness,Food_and_Drink,
              In_flight_Service,In_flight_Wifi_Service,In_flight_Entertainment,Baggage_Handling]

        data=np.concatenate([[data[:1]],[data[3:]],ohe.transform([data[1:3]])],axis=1)

        # Generate prediction result
        prediction=model.predict(data)[0]
        st.session_state.show_popup=True

        if st.session_state.show_popup:
            # Show result dialog with a styled outcome message
            @st.dialog(" ")
            def show_result():
                if prediction==1:
                    result_color="#22c55e"
                    emoji="😊"
                    msg1="It seems you are satisfied"
                    msg2=(
                        f"<div style='font-family: Inter, Arial, sans-serif; font-size:18px; line-height:1.6;'>"
                        f"<span style='color:#7de2c5; font-weight:bold;'>Thank you, {Prefix} {Full_Name}!</span><br>"
                        f"<span style='color:#dfe7ff;'>We are happy that you enjoyed your flight</span><br>"
                        f"<span style='color:#ffcf5c; font-style:italic;'>We look forward to seeing you again</span>"
                        f"</div>"
                    )
                else:
                    result_color="#ff6b7d"
                    emoji="😞"
                    msg1="It seems you are neutral or dissatisfied"
                    msg2=(
                        f"<div style='font-family: Inter, Arial, sans-serif; font-size:18px; line-height:1.6;'>"
                        f"<span style='color:#ffd0d6; font-weight:bold;'>"
                        f"Sorry for the inconvenience, {Prefix} {Full_Name}</span><br>"
                        f"<span style='color:#ffe9ed;'>We value your feedback</span><br>"
                        f"<span style='color:#ffcf5c; font-style:italic;'>We will work to improve your next experience</span>"
                        f"</div>"
                    )

                st.markdown(
                    f"""
                    <div style="
                        background: linear-gradient(135deg,rgba(8,17,34,0.98),rgba(12,24,44,0.98));
                        border: 1px solid {result_color};
                        border-radius: 22px;
                        padding: 28px;
                        text-align: center;
                        box-shadow: 0 20px 45px rgba(0,0,0,0.32);
                        color: #f8f9fa;
                    ">
                        <h1 style='font-size:50px; margin: 0 0 10px;'>{emoji}</h1>
                        <h2 style='color:{result_color}; margin-bottom:16px;'>{msg1}</h2>
                        <h3 style='margin-top:12px;'>{msg2}</h3>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                # Style close button based on prediction outcome
                close_button_color="#22c55e" if prediction==1 else "#ff6b7d"

                st.markdown(
                    f"""
                    <style>
                        .stDialog div.stButton > button {{
                            width: 560px !important;
                            max-width: 100% !important;
                            min-width: 320px;
                            height: 56px;
                            font-size: 16px;
                            font-weight: 700;
                            background: {close_button_color};
                            color: white;
                            border-radius: 14px;
                            border: none;
                            box-shadow: 0 12px 24px rgba(0,0,0,0.22);
                            transition: transform 0.2s ease, box-shadow 0.2s ease, filter 0.2s ease;
                        }}

                        .stDialog div.stButton > button:hover {{
                            transform: translateY(-2px);
                            box-shadow: 0 16px 30px rgba(0,0,0,0.28);
                            background: white;
                            color: {close_button_color};
                        }}
                    </style>
                    """,
                    unsafe_allow_html=True,
                )

                col_close_1,col_close_2,col_close_3=st.columns([1,50,1])
                with col_close_2:
                    if st.button("Close"):
                        st.rerun()

            show_result()

    st.markdown("</div>",unsafe_allow_html=True)

main()

#Sample inputs
#[48, 'First-time', 'Business', 'Business', 1190, 3, 4, 3, 3, 5, 2, 5, 5, 5, 3, 5, 5],    #0
#[56, 'First-time', 'Personal', 'Economy', 227, 2, 1, 3, 4, 5, 2, 4, 4, 4, 2, 4, 4],      #0
#[28, 'First-time', 'Business', 'Business', 821, 1, 3, 1, 2, 2, 5, 2, 2, 4, 1, 2, 3],     #0
#[52, 'Returning', 'Personal', 'Economy', 853, 2, 3, 2, 3, 2, 3, 2, 2, 5, 2, 2, 5],       #0
#[77, 'Returning', 'Business', 'Economy Plus', 821, 5, 1, 4, 4, 4, 5, 4, 4, 2, 4, 4, 3],  #0

#[35, 'Returning', 'Business', 'Business', 821, 2, 3, 5, 5, 4, 5, 5, 3, 5, 2, 5, 5],      #1
#[70, 'Returning', 'Personal', 'Economy', 108, 0, 5, 4, 3, 4, 0, 5, 4, 3, 5, 3, 3],       #1
#[43, 'First-time', 'Personal', 'Economy', 888, 5, 2, 1, 4, 4, 4, 4, 4, 4, 5, 4, 4],      #1
#[46, 'First-time', 'Business', 'Economy Plus', 280, 3, 1, 4, 5, 1, 5, 1, 5, 5, 5, 5, 5], #1
#[24, 'First-time', 'Business', 'Business', 431, 4, 5, 4, 3, 4, 4, 5, 2, 3, 4, 3, 1]]     #1