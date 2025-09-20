import streamlit as st
import requests
import streamlit.components.v1 as components
import time

API_URL = "http://127.0.0.1:8000"  # FastAPI backend

# Configure page
st.set_page_config(
    page_title="RazorPay Portal",
    page_icon="💳",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Dark Glassmorphism Theme CSS
st.markdown("""
<style>
    /* Dark Theme Base */
    .stApp {
        background: linear-gradient(135deg, #0c0c0c 0%, #1a1a2e 50%, #16213e 100%);
        color: #ffffff;
    }
    
    .main > div {
        padding-top: 3rem;
    }
    
    /* Glassmorphism Container */
    .glass-container {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        padding: 2.5rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        margin: 2rem auto;
        max-width: 500px;
        text-align: center;
    }
    
    /* Title Styling */
    .portal-title {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea, #764ba2, #f093fb);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        text-align: center;
    }
    
    .portal-subtitle {
        color: rgba(255, 255, 255, 0.7);
        font-size: 1.1rem;
        margin-bottom: 2rem;
        text-align: center;
    }
    
    /* Amount Input */
    .amount-label {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1.2rem;
        font-weight: 500;
        margin-bottom: 1rem;
        display: block;
    }
    
    /* Override Streamlit input styling */
    .stNumberInput > div > div > input {
        background: rgba(255, 255, 255, 0.1) !important;
        backdrop-filter: blur(10px) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 15px !important;
        color: #ffffff !important;
        font-size: 1.5rem !important;
        text-align: center !important;
        padding: 1rem !important;
        font-weight: 600 !important;
    }
    
    .stNumberInput > div > div > input:focus {
        border: 1px solid rgba(102, 126, 234, 0.8) !important;
        box-shadow: 0 0 20px rgba(102, 126, 234, 0.3) !important;
    }
    
    /* Glass Button */
    .glass-button {
        background: rgba(102, 126, 234, 0.2);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border: 1px solid rgba(102, 126, 234, 0.3);
        border-radius: 50px;
        color: #ffffff;
        font-size: 1.3rem;
        font-weight: 600;
        padding: 1rem 3rem;
        margin: 2rem 0;
        cursor: pointer;
        transition: all 0.3s ease;
        width: 100%;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.2);
    }
    
    .glass-button:hover {
        background: rgba(102, 126, 234, 0.3);
        transform: translateY(-2px);
        box-shadow: 0 12px 40px rgba(102, 126, 234, 0.4);
        border: 1px solid rgba(102, 126, 234, 0.5);
    }
    
    /* Override Streamlit button */
    .stButton > button {
        background: rgba(102, 126, 234, 0.2) !important;
        backdrop-filter: blur(15px) !important;
        -webkit-backdrop-filter: blur(15px) !important;
        border: 1px solid rgba(102, 126, 234, 0.3) !important;
        border-radius: 50px !important;
        color: #ffffff !important;
        font-size: 1.3rem !important;
        font-weight: 600 !important;
        padding: 1rem 3rem !important;
        width: 100% !important;
        height: auto !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.2) !important;
    }
    
    .stButton > button:hover {
        background: rgba(102, 126, 234, 0.3) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 12px 40px rgba(102, 126, 234, 0.4) !important;
        border: 1px solid rgba(102, 126, 234, 0.5) !important;
    }
    
    /* Amount Display */
    .amount-display {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1.5rem 0;
        backdrop-filter: blur(10px);
    }
    
    .amount-text {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    
    /* Status Messages */
    .success-glass {
        background: rgba(76, 175, 80, 0.15);
        border: 1px solid rgba(76, 175, 80, 0.3);
        backdrop-filter: blur(15px);
        border-radius: 15px;
        padding: 1rem;
        margin: 1rem 0;
        color: #4caf50;
    }
    
    .error-glass {
        background: rgba(244, 67, 54, 0.15);
        border: 1px solid rgba(244, 67, 54, 0.3);
        backdrop-filter: blur(15px);
        border-radius: 15px;
        padding: 1rem;
        margin: 1rem 0;
        color: #f44336;
    }
    
    /* Loading */
    .loading-glass {
        background: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(15px);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        text-align: center;
    }
    
    .loading-spinner {
        border: 3px solid rgba(255, 255, 255, 0.3);
        border-top: 3px solid #667eea;
        border-radius: 50%;
        width: 40px;
        height: 40px;
        animation: spin 1s linear infinite;
        margin: 0 auto 1rem;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Security Badge */
    .security-badge {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 25px;
        padding: 0.5rem 1rem;
        margin: 1rem 0;
        font-size: 0.9rem;
        color: rgba(255, 255, 255, 0.8);
        display: inline-block;
    }
    
    /* Hide Streamlit elements */
    .stDeployButton {display: none;}
    footer {visibility: hidden;}
    .stApp > header {visibility: hidden;}
    #MainMenu {visibility: hidden;}
    
    /* Override Streamlit success/error */
    .stSuccess, .stError {
        background: transparent !important;
        border: none !important;
    }
    
    .stSuccess > div, .stError > div {
        background: rgba(76, 175, 80, 0.15) !important;
        border: 1px solid rgba(76, 175, 80, 0.3) !important;
        backdrop-filter: blur(15px) !important;
        border-radius: 15px !important;
        color: #4caf50 !important;
    }
    
    .stError > div {
        background: rgba(244, 67, 54, 0.15) !important;
        border: 1px solid rgba(244, 67, 54, 0.3) !important;
        color: #f44336 !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'payment_processing' not in st.session_state:
    st.session_state.payment_processing = False

# Main Container


# Title
st.markdown("""
<h1 class="portal-title">💳 RazorPay</h1>
<p class="portal-subtitle">Secure Payment Gateway</p>
""", unsafe_allow_html=True)

# Amount Input
st.markdown('<span class="amount-label">💰 Enter Amount (INR)</span>', unsafe_allow_html=True)

amount = st.number_input(
    "", 
    min_value=1, 
    max_value=100000,
    step=1, 
    value=500,
    label_visibility="collapsed"
)

# Amount Display
if amount > 0:
    st.markdown(f"""
    <div class="amount-display">
        <div class="amount-text">₹{amount:,}</div>
    </div>
    """, unsafe_allow_html=True)

# Pay Button
if st.button("🚀 Pay Now", key="pay_btn"):
    if amount > 0:
        st.session_state.payment_processing = True
        
        with st.spinner("Creating payment order..."):
            try:
                response = requests.post(f"{API_URL}/create_order", json={"amount": amount}, timeout=10)
                
                if response.status_code == 200:
                    order_data = response.json()
                    st.success(f"✅ Order Created: {order_data['order_id']}")
                    
                    # Auto-trigger Razorpay popup
                    time.sleep(1)
                    
                    # Razorpay Integration - Auto Popup
                    html_code = f"""
                    <!DOCTYPE html>
                    <html>
                    <head>
                        <meta charset="UTF-8">
                        <meta name="viewport" content="width=device-width, initial-scale=1.0">
                        <script src="https://checkout.razorpay.com/v1/checkout.js"></script>
                        <style>
                            body {{
                                background: linear-gradient(135deg, #0c0c0c 0%, #1a1a2e 50%, #16213e 100%);
                                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                                margin: 0;
                                padding: 20px;
                                min-height: 100vh;
                                display: flex;
                                justify-content: center;
                                align-items: center;
                                color: white;
                            }}
                            
                            .status-container {{
                                background: rgba(255, 255, 255, 0.1);
                                backdrop-filter: blur(20px);
                                -webkit-backdrop-filter: blur(20px);
                                border-radius: 20px;
                                border: 1px solid rgba(255, 255, 255, 0.2);
                                padding: 2rem;
                                text-align: center;
                                max-width: 400px;
                                width: 100%;
                                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
                            }}
                            
                            .status-title {{
                                font-size: 1.5rem;
                                margin-bottom: 1rem;
                                color: rgba(255, 255, 255, 0.9);
                                font-weight: 500;
                            }}
                            
                            .amount-text {{
                                font-size: 2.5rem;
                                font-weight: 700;
                                margin: 1rem 0;
                                background: linear-gradient(135deg, #667eea, #764ba2);
                                -webkit-background-clip: text;
                                -webkit-text-fill-color: transparent;
                            }}
                            
                            .status-message {{
                                background: rgba(255, 255, 255, 0.05);
                                border: 1px solid rgba(255, 255, 255, 0.1);
                                backdrop-filter: blur(10px);
                                border-radius: 15px;
                                padding: 1.5rem;
                                margin: 1rem 0;
                                display: none;
                            }}
                            
                            .success {{ 
                                background: rgba(76, 175, 80, 0.15);
                                border: 1px solid rgba(76, 175, 80, 0.3);
                                color: #4caf50;
                            }}
                            
                            .error {{ 
                                background: rgba(244, 67, 54, 0.15);
                                border: 1px solid rgba(244, 67, 54, 0.3);
                                color: #f44336;
                            }}
                            
                            .opening {{
                                background: rgba(102, 126, 234, 0.15);
                                border: 1px solid rgba(102, 126, 234, 0.3);
                                color: #667eea;
                                display: block;
                            }}
                            
                            .popup-info {{
                                color: rgba(255, 255, 255, 0.7);
                                font-size: 0.95rem;
                                margin-top: 1rem;
                            }}
                        </style>
                    </head>
                    <body>
                        <div class="status-container">
                            <div class="status-title">Payment Gateway</div>
                            <div class="amount-text">₹{amount:,}</div>
                            
                            <div id="opening-msg" class="status-message opening">
                                <p><strong>🚀 Opening Razorpay Checkout...</strong></p>
                                <p>The payment window will open automatically</p>
                            </div>
                            
                            <div id="success-msg" class="status-message success">
                                <h3>✅ Payment Successful!</h3>
                                <p>Your payment has been verified successfully.</p>
                            </div>
                            
                            <div id="error-msg" class="status-message error">
                                <h3>❌ Payment Failed</h3>
                                <p id="error-text">Payment verification failed.</p>
                            </div>
                            
                            <div class="popup-info">
                                💡 Complete your payment using UPI, Cards, or NetBanking
                            </div>
                        </div>
                        
                        <script>
                            var options = {{
                                "key": "rzp_test_RJ9NCeQUUzAbxM",
                                "amount": "{amount * 100}",
                                "currency": "INR",
                                "name": "Shirt",
                                "description": "Payment for your order",
                                "order_id": "{order_data['order_id']}",
                                "image": "data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iNDAiIGhlaWdodD0iNDAiIHZpZXdCb3g9IjAgMCA0MCA0MCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHJlY3Qgd2lkdGg9IjQwIiBoZWlnaHQ9IjQwIiByeD0iOCIgZmlsbD0iIzAwMDAwMCIvPgo8cGF0aCBkPSJNMTIgMTZIMjhWMjhIMTJWMTZaIiBzdHJva2U9IndoaXRlIiBzdHJva2Utd2lkdGg9IjIiIGZpbGw9Im5vbmUiLz4KPC9zdmc+",
                                "handler": function (response) {{
                                    document.getElementById('opening-msg').style.display = 'none';
                                    
                                    // Show processing state
                                    var processingMsg = document.createElement('div');
                                    processingMsg.id = 'processing-msg';
                                    processingMsg.className = 'status-message opening';
                                    processingMsg.innerHTML = '<p><strong>🔄 Verifying Payment...</strong></p><p>Please wait while we confirm your transaction</p>';
                                    document.querySelector('.status-container').insertBefore(processingMsg, document.getElementById('success-msg'));
                                    processingMsg.style.display = 'block';
                                    
                                    fetch("{API_URL}/verify_payment", {{
                                        method: "POST",
                                        headers: {{"Content-Type": "application/json"}},
                                        body: JSON.stringify({{
                                            razorpay_order_id: response.razorpay_order_id,
                                            razorpay_payment_id: response.razorpay_payment_id,
                                            razorpay_signature: response.razorpay_signature
                                        }})
                                    }})
                                    .then(res => res.json())
                                    .then(data => {{
                                        processingMsg.style.display = 'none';
                                        if (data.status === "Payment Verified") {{
                                            document.getElementById('success-msg').style.display = 'block';
                                        }} else {{
                                            document.getElementById('error-msg').style.display = 'block';
                                            document.getElementById('error-text').innerText = data.message || 'Payment verification failed.';
                                        }}
                                    }})
                                    .catch(err => {{
                                        processingMsg.style.display = 'none';
                                        document.getElementById('error-msg').style.display = 'block';
                                        document.getElementById('error-text').innerText = 'Network error during verification.';
                                    }});
                                }},
                                "modal": {{
                                    "ondismiss": function() {{
                                        document.getElementById('opening-msg').style.display = 'none';
                                        var dismissMsg = document.createElement('div');
                                        dismissMsg.className = 'status-message error';
                                        dismissMsg.innerHTML = '<p><strong>❌ Payment Cancelled</strong></p><p>You closed the payment window</p>';
                                        document.querySelector('.status-container').appendChild(dismissMsg);
                                        dismissMsg.style.display = 'block';
                                    }}
                                }},
                                "prefill": {{
                                    "name": "Customer",
                                    "email": "customer@example.com",
                                    "contact": "9999999999"
                                }},
                                "notes": {{
                                    "address": "Customer Address",
                                    "merchant_order_id": "{order_data['order_id']}"
                                }},
                                "theme": {{
                                    "color": "#528FF0",
                                    "backdrop_color": "rgba(0,0,0,0.5)"
                                }},
                                "method": {{
                                    "netbanking": true,
                                    "card": true,
                                    "upi": true,
                                    "wallet": true,
                                    "paylater": true
                                }}
                            }};
                            
                            var rzp1 = new Razorpay(options);
                            
                            // Handle payment failures
                            rzp1.on('payment.failed', function (response) {{
                                document.getElementById('opening-msg').style.display = 'none';
                                document.getElementById('error-msg').style.display = 'block';
                                document.getElementById('error-text').innerText = response.error.description || 'Payment failed. Please try again.';
                            }});
                            
                            // Auto-open payment popup immediately
                            setTimeout(() => {{
                                rzp1.open();
                            }}, 800);
                        </script>
                    </body>
                    </html>
                    """
                    
                    components.html(html_code, height=500)
                    
                else:
                    st.error("❌ Failed to create order")
                    
            except requests.exceptions.Timeout:
                st.error("⏰ Request timeout")
            except requests.exceptions.ConnectionError:
                st.error("🔌 Connection error")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    else:
        st.warning("⚠️ Please enter a valid amount")

# Security Badge
st.markdown('<div class="security-badge">🔐 Secured by Razorpay</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

