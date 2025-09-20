from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import razorpay
import hmac
import hashlib
import os
from dotenv import load_dotenv
from pymongo import MongoClient
from fastapi.responses import JSONResponse

load_dotenv()

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_methods=["*"],
    allow_headers=["*"]
)

# MongoDB setup
MONGO_URI = os.getenv("MONGO_URI")

# ✅ Connect to MongoDB with TLS
client = MongoClient(MONGO_URI, tls=True, tlsAllowInvalidCertificates=True)
db = client["payment_db"]
payments = db["payments"]

@app.get("/")
def home():
    return {"msg": "Payment API running with MongoDB!"}

# Razorpay client
rzp = razorpay.Client(auth=(os.getenv("RAZORPAY_KEY_ID"), os.getenv("RAZORPAY_KEY_SECRET")))

# -------------------------
# Request Models
# -------------------------
class OrderRequest(BaseModel):
    amount: int

class PaymentVerification(BaseModel):
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str



# -------------------------
# Create Order
# -------------------------
@app.post("/create_order")
async def create_order(data: OrderRequest):
    amount = data.amount
    order = rzp.order.create({
        "amount": amount * 100,  # in paise
        "currency": "INR",
        "payment_capture": 1
    })
    payments.insert_one({
        "order_id": order['id'],
        "status": "created",
        "amount": amount
    })
    return {"order_id": order['id'], "amount": amount, "currency": "INR"}


# -------------------------
# Verify Payment (Frontend)
# -------------------------
@app.post("/verify_payment")
async def verify_payment(data: PaymentVerification):
    key_secret = os.getenv("RAZORPAY_KEY_SECRET")
    msg = f"{data.razorpay_order_id}|{data.razorpay_payment_id}"
    generated_signature = hmac.new(
        bytes(key_secret, 'utf-8'),
        bytes(msg, 'utf-8'),
        hashlib.sha256
    ).hexdigest()

    if generated_signature == data.razorpay_signature:
        payments.update_one(
            {"order_id": data.razorpay_order_id},
            {"$set": {"status": "paid", "payment_id": data.razorpay_payment_id}}
        )
        return {"status": "Payment Verified"}
    else:
        raise HTTPException(status_code=400, detail="Invalid Signature")


# -------------------------
# Webhook (Razorpay → Server)
# -------------------------
@app.post("/webhook")
async def razorpay_webhook(request: Request):
    try:
        body = await request.body()
        signature = request.headers.get("X-Razorpay-Signature")
        key_secret = os.getenv("RAZORPAY_KEY_SECRET")

        # Verify webhook signature
        generated_signature = hmac.new(
            key_secret.encode(), body, hashlib.sha256
        ).hexdigest()

        if generated_signature != signature:
            raise HTTPException(status_code=400, detail="Invalid Webhook Signature")

        payload = await request.json()
        event = payload.get("event")

        if event == "payment.captured":
            payment_id = payload["payload"]["payment"]["entity"]["id"]
            order_id = payload["payload"]["payment"]["entity"]["order_id"]

            payments.update_one(
                {"order_id": order_id},
                {"$set": {"status": "paid", "payment_id": payment_id}}
            )

        return JSONResponse(content={"status": "success"})

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
