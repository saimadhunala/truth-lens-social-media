import streamlit as st
import random
import base64
import re
from datetime import datetime
from PIL import Image
import io
import cv2
import numpy as np
try:
    import pytesseract
    OCR_AVAILABLE = True
except ImportError:
    OCR_AVAILABLE = False

st.set_page_config(
    page_title="TruthPlus Social",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, .stApp {
    background: #0a0a0f !important;
    font-family: 'DM Sans', sans-serif;
    color: #e8e8f0;
}

.stApp > header { display: none !important; }

.block-container {
    padding: 0 !important;
    max-width: 640px !important;
    margin: 0 auto;
}

.tp-header {
    background: linear-gradient(135deg, #0d0d1a 0%, #111128 100%);
    border-bottom: 1px solid rgba(100,80,255,0.3);
    padding: 18px 28px;
    display: flex;
    align-items: center;
    gap: 12px;
    position: sticky;
    top: 0;
    z-index: 100;
    backdrop-filter: blur(10px);
    margin-bottom: 24px;
}

.tp-logo {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 22px;
    background: linear-gradient(90deg, #7c6fff, #ff6fb4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -0.5px;
}

.tp-tagline {
    font-size: 11px;
    color: rgba(200,200,230,0.4);
    font-weight: 300;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-top: 1px;
}

.compose-card {
    background: #111128;
    border: 1px solid rgba(100,80,255,0.2);
    border-radius: 16px;
    padding: 20px;
    margin: 0 16px 24px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
}

.compose-title {
    font-family: 'Syne', sans-serif;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: rgba(150,140,255,0.8);
    margin-bottom: 14px;
}

div[data-testid="stTextArea"] textarea {
    background: #0d0d1a !important;
    border: 1px solid rgba(100,80,255,0.25) !important;
    border-radius: 10px !important;
    color: #e8e8f0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 15px !important;
    padding: 14px !important;
    min-height: 100px !important;
    resize: vertical !important;
    transition: border-color 0.2s;
}

div[data-testid="stTextArea"] textarea:focus {
    border-color: rgba(124,111,255,0.6) !important;
    box-shadow: 0 0 0 3px rgba(124,111,255,0.1) !important;
}

div[data-testid="stFileUploader"] {
    background: #0d0d1a !important;
    border: 1px dashed rgba(100,80,255,0.3) !important;
    border-radius: 10px !important;
    padding: 8px !important;
}

div[data-testid="stFileUploader"] label {
    color: rgba(200,200,230,0.5) !important;
    font-size: 13px !important;
}

div[data-testid="stButton"] button {
    background: linear-gradient(135deg, #7c6fff, #ff6fb4) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 14px !important;
    letter-spacing: 1px !important;
    padding: 10px 28px !important;
    width: 100% !important;
    transition: opacity 0.2s, transform 0.1s !important;
    cursor: pointer !important;
}

div[data-testid="stButton"] button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}

.feed-label {
    font-family: 'Syne', sans-serif;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: rgba(150,140,255,0.5);
    padding: 0 20px;
    margin-bottom: 14px;
}

.post-card {
    background: #111128;
    border: 1px solid rgba(100,80,255,0.15);
    border-radius: 16px;
    margin: 0 16px 20px;
    overflow: hidden;
    box-shadow: 0 4px 24px rgba(0,0,0,0.3);
    transition: border-color 0.2s;
}

.post-card:hover { border-color: rgba(100,80,255,0.3); }

.post-header {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 14px 18px 10px;
}

.avatar {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 14px;
    color: white;
    flex-shrink: 0;
}

.post-meta { flex: 1; }

.post-username {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 14px;
    color: #e8e8f0;
}

.post-time {
    font-size: 11px;
    color: rgba(200,200,230,0.35);
    margin-top: 1px;
}

.post-body {
    padding: 4px 18px 14px;
    font-size: 15px;
    line-height: 1.6;
    color: #d0d0e8;
}

.post-img {
    width: 100%;
    max-height: 300px;
    object-fit: cover;
    border-top: 1px solid rgba(100,80,255,0.1);
    border-bottom: 1px solid rgba(100,80,255,0.1);
}

.detection-panel {
    background: #0d0d1a;
    border-top: 1px solid rgba(100,80,255,0.15);
    padding: 14px 18px;
}

.detection-title {
    font-family: 'Syne', sans-serif;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: rgba(150,140,255,0.5);
    margin-bottom: 10px;
}

.detection-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 7px 0;
    border-bottom: 1px solid rgba(100,80,255,0.07);
}

.detection-row:last-child { border-bottom: none; }

.det-label {
    font-size: 13px;
    color: rgba(200,200,230,0.65);
    display: flex;
    align-items: center;
    gap: 7px;
}

.badge {
    font-family: 'Syne', sans-serif;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    padding: 3px 10px;
    border-radius: 20px;
    text-transform: uppercase;
}

.badge-green { background: rgba(0,220,130,0.15); color: #00dc82; border: 1px solid rgba(0,220,130,0.3); }
.badge-red { background: rgba(255,70,80,0.15); color: #ff4650; border: 1px solid rgba(255,70,80,0.3); }
.badge-orange { background: rgba(255,160,50,0.15); color: #ffa032; border: 1px solid rgba(255,160,50,0.3); }

.conf-bar-bg {
    width: 80px;
    height: 4px;
    background: rgba(255,255,255,0.08);
    border-radius: 4px;
    overflow: hidden;
    display: inline-block;
    margin-left: 8px;
    vertical-align: middle;
}

.conf-bar-fill {
    height: 100%;
    border-radius: 4px;
}

.empty-feed {
    text-align: center;
    padding: 60px 20px;
    color: rgba(200,200,230,0.25);
}

.empty-feed .empty-icon { font-size: 48px; margin-bottom: 12px; }
.empty-feed p { font-size: 14px; letter-spacing: 0.5px; }

div[data-testid="stTextInput"] input {
    background: #0d0d1a !important;
    border: 1px solid rgba(100,80,255,0.25) !important;
    border-radius: 10px !important;
    color: #e8e8f0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
}

div[data-testid="stTextInput"] input:focus {
    border-color: rgba(124,111,255,0.6) !important;
    box-shadow: 0 0 0 3px rgba(124,111,255,0.1) !important;
}

label[data-testid="stWidgetLabel"] p {
    color: rgba(200,200,230,0.5) !important;
    font-size: 12px !important;
    font-family: 'DM Sans', sans-serif !important;
}

div[data-testid="stAlert"] { display: none !important; }

.stSpinner { display: none; }
</style>
""", unsafe_allow_html=True)

AVATAR_COLORS = ["#7c6fff","#ff6fb4","#00dc82","#ffa032","#38bdf8","#e879f9","#fb923c","#a3e635"]
USERNAMES = ["nova_eye","truthseeker","pixel_watch","factcheck_bot","signal_real","verify_now","lens_sharp","data_scout"]

def get_avatar_color(username):
    return AVATAR_COLORS[hash(username) % len(AVATAR_COLORS)]

def extract_text_from_image(image_bytes):
    if not OCR_AVAILABLE:
        return ""
    try:
        np_arr = np.frombuffer(image_bytes, np.uint8)
        img_cv = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
        gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
        pil_img = Image.fromarray(gray)
        extracted = pytesseract.image_to_string(pil_img, config="--psm 6")
        return extracted.strip()
    except Exception:
        return ""

def detect_fake_news(text):
    FAKE_KEYWORDS = [
        "shocking","leaked","secret","government","mind control","conspiracy","hoax",
        "breaking","exposed","miracle","they don't want","proof","illuminati","cover-up",
        "wake up","plandemic","fake news","false flag","deep state","chemtrails",
        "microchip","depopulation","new world order","crisis actor","controlled media",
        "suppressed","banned","censored","what they don't tell","hidden truth",
        "mainstream media lies","doctors hate","big pharma","cure they hide",
        "urgent","alert","share before deleted","must see","unbelievable"
    ]
    CREDIBLE_MARKERS = [
        "according to","study shows","researchers","reported","confirmed",
        "data indicates","per","published","peer-reviewed","journal","university",
        "said in a statement","official","spokesperson","statistics show","analysis"
    ]
    text_lower = text.lower()
    text_upper = text.upper()

    fake_hits = sum(1 for kw in FAKE_KEYWORDS if kw in text_lower)
    cred_hits = sum(1 for m in CREDIBLE_MARKERS if m in text_lower)

    excl_count = text.count("!")
    question_spam = text.count("?") > 3

    alpha_chars = [c for c in text if c.isalpha()]
    caps_ratio = sum(1 for c in alpha_chars if c.isupper()) / max(len(alpha_chars), 1)

    all_caps_words = sum(1 for w in text.split() if len(w) > 3 and w.isupper())

    url_shorteners = len(re.findall(r"bit\.ly|tinyurl|t\.co|goo\.gl", text_lower))

    score = 0
    score += fake_hits * 22
    score += excl_count * 6
    score += (10 if question_spam else 0)
    score += caps_ratio * 50
    score += all_caps_words * 8
    score += url_shorteners * 12
    score -= cred_hits * 18

    noise = random.randint(-5, 5)
    score = max(5, min(95, score + noise))

    if score >= 45:
        return "Fake", int(score), "red"
    return "Real", int(100 - score), "green"

def detect_ai_text(text):
    ai_patterns = [
        r"\bin conclusion\b", r"\bit is (important|worth|crucial|essential) to (note|mention)",
        r"\bfurthermore\b", r"\bmoreover\b", r"\badditionally\b", r"\bin summary\b",
        r"\bthis (is|provides|offers|represents) a", r"\bultimately\b",
        r"\bcomprehensive\b", r"\bvarious (aspects|factors|elements)\b",
        r"\boverall\b.*\bperspective\b"
    ]
    human_patterns = [r"\bi (think|feel|believe|guess|wonder)\b", r"\bhonestly\b",
                      r"\btbh\b", r"\blol\b", r"\bomg\b", r"!{2,}", r"\?{2,}"]
    ai_hits = sum(1 for p in ai_patterns if re.search(p, text, re.I))
    human_hits = sum(1 for p in human_patterns if re.search(p, text, re.I))
    avg_word_len = sum(len(w) for w in text.split()) / max(len(text.split()), 1)
    ai_score = ai_hits * 18 + max(0, avg_word_len - 4.5) * 12 - human_hits * 20 + random.randint(-8, 8)
    ai_score = max(5, min(95, ai_score))
    if ai_score > 50:
        return "AI", ai_score, "orange"
    return "Human", 100 - ai_score, "green"

def detect_image_manipulation(image_bytes):
    try:
        img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        pixels = list(img.getdata())
        sample = pixels[::max(1, len(pixels)//500)]
        brightness_vals = [0.299*r + 0.587*g + 0.114*b for r,g,b in sample]
        avg_b = sum(brightness_vals) / max(len(brightness_vals), 1)
        variance = sum((x - avg_b)**2 for x in brightness_vals) / max(len(brightness_vals), 1)
        noise_score = variance / 1000
        r_vals = [r for r,g,b in sample]
        g_vals = [g for r,g,b in sample]
        b_vals = [b for r,g,b in sample]
        channel_diff = abs(sum(r_vals)/len(r_vals) - sum(g_vals)/len(g_vals)) + \
                       abs(sum(g_vals)/len(g_vals) - sum(b_vals)/len(b_vals))
        manip_score = min(95, max(5, noise_score * 2 + channel_diff * 0.8 + random.randint(-12, 12)))
        if manip_score > 52:
            return "Manipulated", manip_score, "red"
        return "Real", 100 - manip_score, "green"
    except Exception:
        return "Unknown", 50, "orange"

def img_to_b64(image_bytes):
    return base64.b64encode(image_bytes).decode()



def render_post(post, idx):
    avatar_color = get_avatar_color(post["username"])
    initial = post["username"][0].upper()
    detection = post.get("detection", {})
    fn_label, fn_conf, fn_color = detection.get("fake_news", ("?", 50, "orange"))
    ai_label, ai_conf, ai_color = detection.get("ai_text", ("?", 50, "orange"))

    color_map = {"green": "#00dc82", "red": "#ff4650", "orange": "#ffa032"}
    badge_bg  = {"green": "rgba(0,220,130,0.15)", "red": "rgba(255,70,80,0.15)", "orange": "rgba(255,160,50,0.15)"}
    badge_bdr = {"green": "rgba(0,220,130,0.3)",  "red": "rgba(255,70,80,0.3)",  "orange": "rgba(255,160,50,0.3)"}

    def badge(label, color):
        return (f'<span style="font-family:sans-serif;font-size:11px;font-weight:700;'
                f'letter-spacing:1px;padding:3px 10px;border-radius:20px;text-transform:uppercase;'
                f'background:{badge_bg[color]};color:{color_map[color]};border:1px solid {badge_bdr[color]};">'
                f'{label}</span>')

    def bar(conf, color):
        return (f'<span style="width:80px;height:4px;background:rgba(255,255,255,0.08);border-radius:4px;'
                f'overflow:hidden;display:inline-block;margin-left:8px;vertical-align:middle;">'
                f'<span style="display:block;width:{conf}%;height:100%;border-radius:4px;'
                f'background:{color_map[color]};"></span></span>')

    def det_row(icon, label_text, result_label, conf, color):
        return (f'<div style="display:flex;align-items:center;justify-content:space-between;'
                f'padding:7px 0;border-bottom:1px solid rgba(100,80,255,0.07);">'
                f'<span style="font-size:13px;color:rgba(200,200,230,0.65);">{icon} {label_text}</span>'
                f'<span>{badge(result_label, color)}{bar(conf, color)}</span></div>')

    img_html = ""
    if post.get("image_b64"):
        img_html = (f'<img src="data:image/jpeg;base64,{post["image_b64"]}" '
                    f'style="width:100%;max-height:300px;object-fit:cover;'
                    f'border-top:1px solid rgba(100,80,255,0.1);'
                    f'border-bottom:1px solid rgba(100,80,255,0.1);display:block;" alt="post"/>')

    det_html = det_row("&#128269;", "Fake News", fn_label, fn_conf, fn_color)
    det_html += det_row("&#129302;", "AI or Human", ai_label, ai_conf, ai_color)
    if "image_manip" in detection:
        im_label, im_conf, im_color = detection["image_manip"]
        det_html += det_row("&#128444;", "Image", im_label, im_conf, im_color)

    post_text_safe = post["text"].replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")

    st.markdown(
        f'<div style="background:#111128;border:1px solid rgba(100,80,255,0.15);border-radius:16px;'
        f'margin:0 16px 20px;overflow:hidden;box-shadow:0 4px 24px rgba(0,0,0,0.3);">'
        f'<div style="display:flex;align-items:center;gap:10px;padding:14px 18px 10px;">'
        f'<div style="width:36px;height:36px;border-radius:50%;background:{avatar_color};'
        f'display:flex;align-items:center;justify-content:center;'
        f'font-weight:700;font-size:14px;color:white;flex-shrink:0;">{initial}</div>'
        f'<div><div style="font-weight:700;font-size:14px;color:#e8e8f0;">@{post["username"]}</div>'
        f'<div style="font-size:11px;color:rgba(200,200,230,0.35);margin-top:1px;">{post["timestamp"]}</div>'
        f'</div></div>'
        f'<div style="padding:4px 18px 14px;font-size:15px;line-height:1.6;color:#d0d0e8;">{post_text_safe}</div>'
        f'{img_html}'
        f'<div style="background:#0d0d1a;border-top:1px solid rgba(100,80,255,0.15);padding:14px 18px;">'
        f'<div style="font-size:10px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;'
        f'color:rgba(150,140,255,0.5);margin-bottom:10px;">DETECTION RESULTS</div>'
        f'{det_html}'
        f'</div></div>',
        unsafe_allow_html=True
    )

st.markdown("""
<div class="tp-header">
    <div>
        <div class="tp-logo">🛡️ TruthPlus</div>
        <div class="tp-tagline">Social · Verified</div>
    </div>
</div>
""", unsafe_allow_html=True)

if "feed" not in st.session_state:
    st.session_state.feed = []
if "username" not in st.session_state:
    st.session_state.username = random.choice(USERNAMES)

st.markdown('<div class="compose-card">', unsafe_allow_html=True)
st.markdown('<div class="compose-title">✦ New Post</div>', unsafe_allow_html=True)

username_input = st.text_input("Username", value=st.session_state.username, key="username_field", label_visibility="collapsed", placeholder="@username")
post_text = st.text_area("What's happening?", key="post_text", placeholder="Share something... TruthPlus will verify it automatically.", label_visibility="collapsed", height=110)
uploaded_file = st.file_uploader("Attach image (optional)", type=["jpg","jpeg","png","webp"], key="img_upload", label_visibility="collapsed")
post_btn = st.button("⚡ Post & Verify", key="post_button", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

if post_btn:
    text = post_text.strip()
    uname = username_input.strip() or st.session_state.username
    if not text and not uploaded_file:
        st.warning("Write something or upload an image before posting.")
    else:
        with st.spinner("Analyzing..."):
            img_b64 = None
            ocr_text = ""
            img_bytes = None

            if uploaded_file:
                img_bytes = uploaded_file.read()
                img_b64 = img_to_b64(img_bytes)
                ocr_text = extract_text_from_image(img_bytes)

            combined_text = " ".join(filter(None, [text, ocr_text])).strip()
            if not combined_text:
                combined_text = text or "no text"

            fn = detect_fake_news(combined_text)
            ai = detect_ai_text(combined_text)
            detection = {"fake_news": fn, "ai_text": ai}

            if img_bytes:
                detection["image_manip"] = detect_image_manipulation(img_bytes)

            display_text = text if text else "[Image post]"
            if ocr_text:
                display_text = text + (f'\n\n📄 *Text extracted from image:* "{ocr_text[:200]}{"..." if len(ocr_text)>200 else ""}"' if text else f'📄 *Text extracted from image:* "{ocr_text[:200]}{"..." if len(ocr_text)>200 else ""}"')

            st.session_state.username = uname
            new_post = {
                "username": uname,
                "timestamp": datetime.now().strftime("%b %d, %Y · %I:%M %p"),
                "text": display_text,
                "image_b64": img_b64,
                "detection": detection,
            }
            st.session_state.feed.insert(0, new_post)
        st.rerun()

if st.session_state.feed:
    st.markdown(f'<div class="feed-label">— {len(st.session_state.feed)} post{"s" if len(st.session_state.feed)!=1 else ""} in feed —</div>', unsafe_allow_html=True)
    for idx, post in enumerate(st.session_state.feed):
        render_post(post, idx)
else:
    st.markdown("""
    <div class="empty-feed">
        <div class="empty-icon">🌐</div>
        <p>No posts yet. Be the first to share something.</p>
    </div>
    """, unsafe_allow_html=True)
