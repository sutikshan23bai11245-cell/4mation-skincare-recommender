import base64
import mimetypes
from pathlib import Path

import requests
import streamlit as st


API_URL = "http://127.0.0.1:8000"
ASSET_DIR = Path(__file__).parent / "assets" / "products"

st.set_page_config(
    page_title="4Mation Skins",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def inject_css() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Playfair+Display:wght@700;800;900&display=swap');

        html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

        .stApp {
            background:
                radial-gradient(circle at 8% 2%, rgba(255, 181, 137, 0.34), transparent 25%),
                radial-gradient(circle at 90% 12%, rgba(168, 210, 177, 0.40), transparent 28%),
                radial-gradient(circle at 58% 92%, rgba(255, 218, 232, 0.38), transparent 30%),
                linear-gradient(135deg, #e7dbcf 0%, #fbf8ef 48%, #e6efe4 100%);
            color: #182019;
        }

        .main .block-container {
            max-width: 1240px;
            padding-top: 1.25rem;
        }

        [data-testid="stSidebar"], [data-testid="collapsedControl"] { display: none; }

        .site-frame {
            position: relative;
            background: rgba(255, 255, 255, 0.68);
            border: 1px solid rgba(255,255,255,0.88);
            border-radius: 34px;
            padding: 28px;
            box-shadow: 0 35px 95px rgba(60, 48, 38, 0.16);
            overflow: hidden;
        }

        .site-frame:before {
            content: "";
            position: absolute;
            inset: 0;
            background-image:
                linear-gradient(rgba(46, 61, 41, 0.04) 1px, transparent 1px),
                linear-gradient(90deg, rgba(46, 61, 41, 0.04) 1px, transparent 1px);
            background-size: 42px 42px;
            pointer-events: none;
        }

        .nav, .hero, .editorial-grid, .panel, .result, .footer {
            position: relative;
            z-index: 1;
        }

        .nav {
            height: 62px;
            border-radius: 26px;
            padding: 0 18px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            background: rgba(255,255,255,0.38);
            border: 1px solid rgba(255,255,255,0.76);
            backdrop-filter: blur(18px);
            margin-bottom: 22px;
        }

        .logo {
            width: 40px;
            height: 40px;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: #24331f;
            color: #f7efe4;
            font-size: 18px;
            font-weight: 900;
            box-shadow: 0 12px 32px rgba(36, 51, 31, 0.22);
        }

        .nav-links {
            display: flex;
            gap: 24px;
            color: #53644e;
            font-size: 13px;
            font-weight: 900;
        }

        .cart {
            color: #24331f;
            font-size: 24px;
        }

        .hero {
            min-height: 410px;
            padding: 38px 42px;
            border-radius: 30px;
            display: grid;
            grid-template-columns: minmax(0, 1.05fr) minmax(310px, 0.75fr);
            gap: 28px;
            align-items: center;
            background:
                radial-gradient(circle at 88% 25%, rgba(255, 245, 227, 0.72), transparent 20%),
                linear-gradient(135deg, #bfa790 0%, #e7d8c8 46%, #f3ece3 100%);
            border: 1px solid rgba(255,255,255,0.74);
            margin-bottom: 18px;
            overflow: hidden;
        }

        .hero:after {
            content: "";
            position: absolute;
            right: -120px;
            bottom: -130px;
            width: 390px;
            height: 390px;
            border-radius: 50%;
            background: rgba(114, 130, 100, 0.20);
            filter: blur(2px);
        }

        .editorial-word {
            position: absolute;
            left: auto;
            right: 34px;
            bottom: 24px;
            font-family: 'Playfair Display', serif;
            font-size: 112px;
            line-height: 0.8;
            font-weight: 900;
            color: rgba(255, 255, 255, 0.20);
            z-index: 0;
            pointer-events: none;
        }

        .hero-content {
            position: relative;
            z-index: 2;
        }

        .eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 9px 14px;
            border-radius: 999px;
            background: rgba(255,255,255,0.54);
            border: 1px solid rgba(255,255,255,0.74);
            color: #37442f;
            font-size: 12px;
            font-weight: 900;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            margin-bottom: 16px;
        }

        .hero h1 {
            font-family: 'Playfair Display', serif;
            font-size: 90px;
            line-height: 0.84;
            margin: 2px 0 14px;
            letter-spacing: 0;
            max-width: 720px;
            color: #fffaf2;
            text-shadow: 0 18px 44px rgba(56, 44, 35, 0.27);
        }

        .hero-copy {
            max-width: 500px;
            color: #273120;
            font-size: 15px;
            line-height: 1.6;
            margin-top: 12px;
            font-weight: 800;
        }

        .benefit-row {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 22px;
        }

        .benefit {
            padding: 10px 14px;
            border-radius: 999px;
            background: rgba(255,255,255,0.62);
            border: 1px solid rgba(255,255,255,0.85);
            color: #2d3a25;
            font-size: 13px;
            font-weight: 900;
            box-shadow: 0 14px 28px rgba(60, 48, 38, 0.09);
        }

        .hero-art {
            position: relative;
            z-index: 2;
            min-height: 318px;
        }

        .hero-art .glow {
            position: absolute;
            inset: 34px 18px 8px;
            border-radius: 46px;
            background: radial-gradient(circle, rgba(255,255,255,0.86), rgba(250,224,195,0.34) 42%, transparent 72%);
            filter: blur(1px);
        }

        .surface-shadow {
            position: absolute;
            left: 34px;
            right: 26px;
            bottom: 30px;
            height: 38px;
            border-radius: 50%;
            background: rgba(71, 54, 40, 0.18);
            filter: blur(12px);
        }

        .hero-product-photo {
            position: absolute;
            border-radius: 34px;
            overflow: hidden;
            background: rgba(255, 255, 255, 0.50);
            border: 1px solid rgba(255, 255, 255, 0.72);
            box-shadow: 0 34px 58px rgba(65, 45, 29, 0.24);
            transform-style: preserve-3d;
        }

        .hero-product-photo img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            display: block;
            mix-blend-mode: multiply;
        }

        .hero-product-photo.facewash {
            width: 156px;
            height: 178px;
            right: 92px;
            bottom: 46px;
            transform: rotate(3deg);
            z-index: 3;
        }

        .hero-product-photo.balm {
            width: 120px;
            height: 132px;
            right: 2px;
            bottom: 70px;
            transform: rotate(10deg);
            z-index: 2;
        }

        .hero-product-photo.acne {
            width: 112px;
            height: 142px;
            left: 52px;
            bottom: 58px;
            transform: rotate(-10deg);
            z-index: 2;
        }

        .hero-product-photo:after {
            content: "";
            position: absolute;
            inset: 0;
            background: linear-gradient(135deg, rgba(255,255,255,0.30), transparent 42%, rgba(36, 30, 24, 0.10));
            pointer-events: none;
        }

        .mock-jar, .mock-tube, .mock-bottle, .mock-dropper {
            position: absolute;
            transform-style: preserve-3d;
            display: none;
        }

        .mock-jar {
            width: 154px;
            height: 118px;
            right: 76px;
            bottom: 52px;
            border-radius: 30px 30px 44px 44px;
            background:
                linear-gradient(90deg, rgba(255,255,255,0.62), transparent 28%, rgba(91,68,51,0.12) 74%),
                linear-gradient(135deg, #c58d58, #f5d7a8 48%, #996536);
            box-shadow: 0 34px 55px rgba(65, 45, 29, 0.28);
        }

        .mock-jar:before {
            content: "";
            position: absolute;
            left: 15px;
            right: 15px;
            top: -26px;
            height: 42px;
            border-radius: 50%;
            background: linear-gradient(135deg, #1d1c1b, #4a4039 58%, #171513);
            box-shadow: 0 12px 18px rgba(34, 25, 19, 0.18);
        }

        .mock-jar:after {
            content: "4mation";
            position: absolute;
            left: 27px;
            right: 27px;
            top: 42px;
            text-align: center;
            padding: 9px 0;
            border-radius: 16px;
            background: rgba(255,248,237,0.62);
            color: #31402d;
            font-family: 'Playfair Display', serif;
            font-size: 22px;
            font-weight: 900;
        }

        .mock-tube {
            width: 82px;
            height: 218px;
            right: 10px;
            bottom: 42px;
            border-radius: 36px 36px 22px 22px;
            transform: rotate(10deg);
            background:
                linear-gradient(90deg, rgba(255,255,255,0.56), transparent 28%, rgba(0,0,0,0.10) 78%),
                linear-gradient(160deg, #e8eee0, #8fa17e 68%);
            box-shadow: 0 34px 50px rgba(50, 67, 45, 0.22);
        }

        .mock-tube:after {
            content: "";
            position: absolute;
            left: 15px;
            right: 15px;
            bottom: -16px;
            height: 24px;
            border-radius: 10px;
            background: #25231f;
        }

        .mock-bottle {
            width: 92px;
            height: 198px;
            left: 48px;
            bottom: 42px;
            border-radius: 30px 30px 18px 18px;
            background:
                linear-gradient(90deg, rgba(255,255,255,0.55), transparent 30%, rgba(40,30,24,0.12) 80%),
                linear-gradient(160deg, #f1dfc7, #c59c70 62%, #8c694a);
            box-shadow: 0 34px 52px rgba(65, 45, 29, 0.25);
        }

        .mock-bottle:before {
            content: "";
            position: absolute;
            left: 31px;
            top: -34px;
            width: 30px;
            height: 42px;
            border-radius: 10px 10px 4px 4px;
            background: #242421;
        }

        .mock-bottle:after {
            content: "";
            position: absolute;
            left: 20px;
            top: -45px;
            width: 58px;
            height: 12px;
            border-radius: 999px;
            background: #242421;
        }

        .mock-dropper {
            width: 58px;
            height: 164px;
            left: 138px;
            bottom: 58px;
            border-radius: 22px;
            transform: rotate(-12deg);
            background:
                linear-gradient(90deg, rgba(255,255,255,0.55), transparent 34%, rgba(53, 34, 21, 0.16) 82%),
                linear-gradient(180deg, #bd7b55, #f0bd91);
            box-shadow: 0 28px 46px rgba(70, 41, 24, 0.22);
        }

        .mock-dropper:before {
            content: "";
            position: absolute;
            left: 13px;
            top: -28px;
            width: 32px;
            height: 42px;
            border-radius: 12px;
            background: #263520;
        }

        .sparkle {
            position: absolute;
            z-index: 3;
            width: 42px;
            height: 42px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(255,255,255,0.68);
            color: #d06d54;
            font-weight: 900;
            box-shadow: 0 18px 38px rgba(60, 48, 38, 0.14);
        }

        .sparkle.one { top: 18px; right: 82px; }
        .sparkle.two { left: 14px; top: 80px; color: #617b54; }

        .editorial-grid {
            display: grid;
            grid-template-columns: 1fr 1fr 1fr;
            gap: 14px;
            margin-bottom: 22px;
        }

        .editorial-card {
            min-height: 142px;
            border-radius: 26px;
            padding: 18px;
            background:
                linear-gradient(135deg, rgba(255,255,255,0.82), rgba(255,255,255,0.54)),
                radial-gradient(circle at 82% 18%, rgba(243, 152, 123, 0.22), transparent 38%);
            border: 1px solid rgba(255,255,255,0.82);
            position: relative;
            overflow: hidden;
            box-shadow: 0 22px 52px rgba(60,48,38,0.10);
        }

        .editorial-card h3 {
            margin: 0 0 8px;
            color: #1d281b;
            font-size: 21px;
            line-height: 1.08;
        }

        .editorial-card p {
            max-width: 58%;
            margin: 0;
            color: #62705c;
            font-size: 13px;
            line-height: 1.45;
            font-weight: 700;
        }

        .editorial-photo {
            position: absolute;
            right: 12px;
            bottom: 8px;
            width: 138px;
            height: 126px;
            border-radius: 28px;
            display: flex;
            align-items: center;
            justify-content: center;
            background:
                radial-gradient(circle at 42% 34%, rgba(255,255,255,0.95), rgba(244,228,207,0.45) 55%, rgba(220,196,166,0.25));
            transform: perspective(420px) rotateY(-10deg) rotateX(5deg);
        }

        .editorial-photo:before {
            content: "";
            position: absolute;
            left: 20px;
            right: 14px;
            bottom: 0;
            height: 24px;
            border-radius: 50%;
            background: rgba(64, 47, 32, 0.20);
            filter: blur(11px);
        }

        .editorial-photo img {
            position: relative;
            width: 148px;
            height: 148px;
            object-fit: contain;
            transform: rotate(-5deg) translateY(-7px);
            filter: drop-shadow(0 20px 22px rgba(58, 43, 30, 0.20));
        }

        .editorial-photo.glow-shot img {
            transform: rotate(5deg) translateY(-8px);
        }

        .editorial-photo.barrier-shot img {
            width: 142px;
            height: 142px;
            transform: rotate(7deg) translateY(-4px);
        }

        .mini-product {
            position: absolute;
            right: 18px;
            bottom: 14px;
            width: 76px;
            height: 98px;
            border-radius: 22px;
            background:
                linear-gradient(90deg, rgba(255,255,255,0.55), transparent 34%, rgba(0,0,0,0.10) 78%),
                linear-gradient(160deg, #f0c7a5, #9c704e);
            box-shadow: 0 22px 36px rgba(60,48,38,0.18);
        }

        .mini-product:before {
            content: "";
            position: absolute;
            left: 22px;
            top: -16px;
            width: 32px;
            height: 20px;
            border-radius: 8px;
            background: #25231f;
        }

        .mini-product.green {
            border-radius: 34px 34px 18px 18px;
            background:
                linear-gradient(90deg, rgba(255,255,255,0.48), transparent 30%, rgba(0,0,0,0.11) 78%),
                linear-gradient(160deg, #e1ecdc, #748967);
        }

        .mini-product.jar {
            height: 78px;
            width: 90px;
            border-radius: 24px 24px 34px 34px;
            background:
                linear-gradient(90deg, rgba(255,255,255,0.54), transparent 36%, rgba(0,0,0,0.12) 80%),
                linear-gradient(135deg, #cf9161, #f3d7a8);
        }

        .panel {
            background: rgba(255,255,255,0.74);
            border: 1px solid rgba(255,255,255,0.88);
            border-radius: 28px;
            padding: 24px;
            box-shadow: 0 20px 56px rgba(15,23,42,0.08);
            margin-bottom: 18px;
        }

        .panel-title {
            font-size: 22px;
            font-weight: 900;
            margin-bottom: 8px;
            color: #172018;
        }

        .muted {
            color: #52604d;
            font-size: 14px;
            line-height: 1.45;
            font-weight: 650;
        }

        .result {
            padding: 28px;
            border-radius: 30px;
            background:
                radial-gradient(circle at 86% 18%, rgba(255,214,191,0.26), transparent 27%),
                linear-gradient(135deg, #22301f, #7b8b6e);
            color: #fff;
            box-shadow: 0 28px 80px rgba(15,23,42,0.22);
            margin-bottom: 16px;
        }

        .result-label {
            color: #f6dcc0;
            font-size: 12px;
            font-weight: 900;
            letter-spacing: 0.1em;
            text-transform: uppercase;
        }

        .result h2 {
            color: #fff;
            font-family: 'Playfair Display', serif;
            font-size: 42px;
            margin: 8px 0;
        }

        .product-card {
            padding: 18px;
            border-radius: 24px;
            background: rgba(255,255,255,0.92);
            border: 1px solid rgba(60, 48, 38, 0.10);
            margin-bottom: 13px;
            display: grid;
            grid-template-columns: 112px 1fr auto;
            gap: 16px;
            align-items: center;
            box-shadow: 0 18px 42px rgba(60,48,38,0.08);
        }

        .product-shot {
            position: relative;
            width: 102px;
            height: 118px;
            border-radius: 28px;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: visible;
            background:
                radial-gradient(circle at 45% 38%, rgba(255,255,255,0.95), rgba(244,228,207,0.52) 54%, rgba(232,210,186,0.32));
            transform: perspective(420px) rotateY(-8deg) rotateX(4deg);
        }

        .product-shot:before {
            content: "";
            position: absolute;
            left: 14px;
            right: 10px;
            bottom: 2px;
            height: 22px;
            border-radius: 50%;
            background: rgba(66, 47, 32, 0.22);
            filter: blur(10px);
        }

        .product-shot img {
            position: relative;
            width: 116px;
            height: 116px;
            object-fit: contain;
            filter: drop-shadow(0 20px 20px rgba(58, 43, 30, 0.20));
            transform: rotate(-4deg) translateY(-4px);
        }

        .product-shot.serum img,
        .product-shot.beard img,
        .product-shot.balm img {
            width: 124px;
            height: 124px;
        }

        .product-visual {
            width: 76px;
            height: 94px;
            border-radius: 24px 24px 18px 18px;
            position: relative;
            box-shadow:
                inset 12px 0 22px rgba(255,255,255,0.36),
                inset -13px -12px 24px rgba(53, 37, 25, 0.12),
                0 22px 30px rgba(60, 48, 38, 0.14);
            background: linear-gradient(160deg, #efe2cd, #d3bea0);
        }

        .product-visual:before {
            content: "";
            position: absolute;
            top: -10px;
            left: 24px;
            width: 28px;
            height: 16px;
            border-radius: 8px 8px 4px 4px;
            background: #2c2a27;
        }

        .product-visual:after {
            content: "4";
            position: absolute;
            left: 15px;
            right: 15px;
            bottom: 16px;
            height: 28px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(255,248,237,0.62);
            color: #31402d;
            font-weight: 900;
        }

        .visual-cleanser {
            height: 104px;
            background: linear-gradient(160deg, #f5dfc1, #b98158);
        }

        .visual-serum {
            width: 58px;
            border-radius: 20px;
            background: linear-gradient(180deg, #263520 0 28%, #d9865f 28% 100%);
        }

        .visual-sunscreen {
            background: linear-gradient(160deg, #fff4d7, #f4bd5d);
        }

        .visual-moisturizer {
            border-radius: 30px 30px 38px 38px;
            height: 76px;
            background: linear-gradient(135deg, #cf9161, #f3d7a8);
        }

        .visual-balm {
            border-radius: 34px 34px 40px 40px;
            height: 74px;
            background: linear-gradient(135deg, #b97d50, #f2c997);
        }

        .visual-beard {
            background: linear-gradient(160deg, #ddebd7, #667a5b);
        }

        .product-card strong { font-size: 17px; color: #182019; }
        .product-card small { color: #667085; display: block; margin-top: 4px; font-weight: 650; }

        .product-link {
            display: inline-block;
            padding: 9px 13px;
            border-radius: 999px;
            background: #24331f;
            color: #fff8ed !important;
            font-weight: 900;
            text-decoration: none;
            font-size: 13px;
            white-space: nowrap;
            box-shadow: 0 14px 26px rgba(36, 51, 31, 0.18);
        }

        .routine-step {
            display: grid;
            grid-template-columns: 38px 1fr;
            gap: 12px;
            padding: 12px 0;
            border-bottom: 1px solid rgba(15,23,42,0.08);
        }

        .routine-step:last-child { border-bottom: none; }

        .num {
            height: 34px;
            width: 34px;
            border-radius: 14px;
            background: #e8ddca;
            color: #33412d;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 900;
        }

        .reason {
            padding: 16px;
            border-radius: 18px;
            background: #fff8ed;
            border: 1px solid #ead4b7;
            color: #36432f;
            line-height: 1.55;
            font-size: 14px;
            font-weight: 650;
        }

        div.stButton > button {
            width: 100%;
            height: 56px;
            border: 0;
            border-radius: 19px;
            background: linear-gradient(135deg, #ff765d, #ec4e9b);
            color: white;
            font-weight: 900;
            font-size: 16px;
            box-shadow: 0 18px 38px rgba(236,72,153,0.24);
        }

        .stSelectbox div[data-baseweb="select"] > div {
            background: #22252c !important;
            color: #ffffff !important;
            border-radius: 16px !important;
            border: 1px solid rgba(255,255,255,0.18) !important;
            min-height: 50px;
        }

        .stSelectbox div[data-baseweb="select"] span {
            color: #ffffff !important;
            font-weight: 700 !important;
        }

        label, .stSelectbox label, .stRadio label, div[data-testid="stRadio"] p {
            color: #111827 !important;
            font-weight: 850 !important;
        }

        div[data-testid="stRadio"] div[role="radiogroup"] label {
            background: rgba(255, 255, 255, 0.86);
            border: 1px solid rgba(15, 23, 42, 0.10);
            border-radius: 999px;
            padding: 8px 12px;
            margin-right: 8px;
        }

        div[data-testid="stTabs"] [data-baseweb="tab-list"] {
            gap: 8px;
        }

        div[data-testid="stTabs"] button[role="tab"] {
            border-radius: 999px;
            padding: 8px 12px;
        }

        div[data-testid="stTabs"] button[role="tab"] p {
            color: #263520 !important;
            font-weight: 900 !important;
        }

        div[data-testid="stTabs"] button[role="tab"]:hover p {
            color: #ff6259 !important;
        }

        div[data-testid="stTabs"] button[aria-selected="true"] p {
            color: #ff6259 !important;
        }

        div[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
            background-color: #ff6259 !important;
        }

        .footer {
            text-align: center;
            color: #667085;
            font-size: 13px;
            padding: 20px 0 4px;
        }

        @media (max-width: 980px) {
            .hero { grid-template-columns: 1fr; }
            .hero h1 { font-size: 58px; }
            .hero-art { min-height: 270px; }
            .editorial-word { right: 20px; bottom: 18px; font-size: 74px; }
            .editorial-grid { grid-template-columns: 1fr; }
            .editorial-card p { max-width: 62%; }
            .nav-links { display: none; }
            .product-card { grid-template-columns: 72px 1fr; }
            .product-shot { width: 70px; height: 86px; }
            .product-shot img { width: 92px; height: 92px; }
            .product-link { grid-column: 2; width: max-content; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def call_recommend(payload: dict) -> dict:
    response = requests.post(f"{API_URL}/recommend", json=payload, timeout=30)
    response.raise_for_status()
    return response.json()


def render_steps(steps: list[str]) -> None:
    for index, step in enumerate(steps, start=1):
        st.markdown(
            f"""
            <div class="routine-step">
                <div class="num">{index}</div>
                <div>{step}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


@st.cache_data
def image_data_uri(filename: str) -> str:
    path = ASSET_DIR / filename
    if not path.exists():
        return ""
    mime_type = mimetypes.guess_type(path.name)[0] or "image/png"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def visual_class(category: str, name: str) -> str:
    label = f"{category} {name}".lower()
    if "serum" in label:
        return "visual-serum"
    if "sunscreen" in label:
        return "visual-sunscreen"
    if "moisturizer" in label:
        return "visual-moisturizer"
    if "balm" in label:
        return "visual-balm"
    if "beard" in label:
        return "visual-beard"
    return "visual-cleanser"


def product_image_filename(category: str, name: str) -> str:
    label = f"{category} {name}".lower()
    if "teen" in label:
        return "teen-clean-facewash.jpg"
    if "anti acne" in label or "acne serum" in label:
        return "anti-acne-combo.png"
    if "brightening" in label or "dark spot" in label or "pigmentation" in label:
        return "dark-spot-combo.png"
    if "sunscreen" in label:
        return "sunscreen-combo.jpg"
    if "balm" in label:
        return "multi-use-balm.png"
    if "beard" in label:
        return "beard-wash.png"
    if "face wash" in label or "cleanser" in label:
        return "multi-active-face-wash.png"
    return ""


def product_shot_html(category: str, name: str) -> str:
    image_filename = product_image_filename(category, name)
    image_src = image_data_uri(image_filename) if image_filename else ""
    if image_src:
        shot_class = visual_class(category, name).replace("visual-", "")
        return f'<div class="product-shot {shot_class}"><img src="{image_src}" alt="{name}"></div>'
    return f'<div class="product-visual {visual_class(category, name)}"></div>'


inject_css()

hero_facewash = image_data_uri("multi-active-face-wash.png")
hero_acne = image_data_uri("anti-acne-combo.png")
hero_balm = image_data_uri("multi-use-balm.png")
card_clear = image_data_uri("anti-acne-combo.png")
card_glow = image_data_uri("dark-spot-combo.png")
card_barrier = image_data_uri("multi-use-balm.png")

st.markdown(
    f"""
    <div class="site-frame">
    <div class="nav">
        <div class="logo">4R</div>
        <div class="nav-links">
            <span>Skin quiz</span>
            <span>Catalog</span>
            <span>Routine</span>
            <span>Ingredients</span>
        </div>
        <div class="cart">♡</div>
    </div>
    <div class="hero">
        <div class="editorial-word">glow</div>
        <div class="hero-content">
            <div class="eyebrow">✦ 4Mation Skins</div>
            <h1>Your skin, but main character.</h1>
            <div class="hero-copy">
                Build a clean AM/PM routine from your skin type, concern, and age range.
                Discover matching 4Mation products with direct links in one aesthetic flow.
            </div>
            <div class="benefit-row">
                <span class="benefit">Quick skin quiz</span>
                <span class="benefit">AM/PM ritual</span>
                <span class="benefit">Product links</span>
            <span class="benefit">Beauty-tech prototype</span>
            </div>
        </div>
        <div class="hero-art" aria-hidden="true">
            <div class="glow"></div>
            <div class="sparkle one">✦</div>
            <div class="sparkle two">4</div>
            <div class="surface-shadow"></div>
            <div class="hero-product-photo acne"><img src="{hero_acne}" alt=""></div>
            <div class="hero-product-photo facewash"><img src="{hero_facewash}" alt=""></div>
            <div class="hero-product-photo balm"><img src="{hero_balm}" alt=""></div>
            <div class="mock-bottle"></div>
            <div class="mock-dropper"></div>
            <div class="mock-jar"></div>
            <div class="mock-tube"></div>
        </div>
    </div>
    <div class="editorial-grid">
        <div class="editorial-card">
            <h3>Clear skin energy</h3>
            <p>Face wash and serum pairings for acne, oil, and clogged pores.</p>
            <div class="editorial-photo clear-shot"><img src="{card_clear}" alt="Anti-acne skincare combo"></div>
        </div>
        <div class="editorial-card">
            <h3>Glow reset</h3>
            <p>Routine picks for pigmentation, dullness, tan, and uneven tone.</p>
            <div class="editorial-photo glow-shot"><img src="{card_glow}" alt="Dark spot skincare combo"></div>
        </div>
        <div class="editorial-card">
            <h3>Barrier comfort</h3>
            <p>Soft, simple care for dryness, redness, sensitivity, and flaky skin.</p>
            <div class="editorial-photo barrier-shot"><img src="{card_barrier}" alt="Multi-use balm"></div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([0.36, 0.64], gap="large")

with left:
    st.markdown(
        """
        <div class="panel">
            <div class="panel-title">Build your routine</div>
            <div class="muted">Select your skin profile and concern. We will create one clean product routine.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    skin_type = st.selectbox(
        "Skin type",
        [
            "Oily",
            "Dry",
            "Combination",
            "Sensitive",
            "Normal",
            "Acne-prone",
            "Mature",
        ],
    )
    concern = st.selectbox(
        "Skin concern",
        [
            "Acne",
            "Pigmentation",
            "Dryness",
            "Dullness",
            "Sensitivity",
            "Oil Control",
            "Blackheads",
            "Whiteheads",
            "Tan",
            "Redness",
            "Flaky Skin",
            "Beard Care",
        ],
    )
    age_range = st.selectbox("Age range", ["13-19", "20-29", "30+"])
    routine_preference = st.radio("Routine preference", ["Minimal", "Detailed"], horizontal=True)
    submit = st.button("Reveal My Routine")

with right:
    if not submit:
        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Your routine is waiting</div>
                <div class="muted">Choose your profile and reveal a 4Mation-style routine with product links.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        payload = {
            "skin_type": skin_type,
            "concern": concern,
            "age_range": age_range,
            "routine_preference": routine_preference,
        }
        try:
            data = call_recommend(payload)
        except Exception as exc:
            st.error(
                "The recommendation service is not running. Start it in Terminal 1, then refresh this page."
            )
            st.exception(exc)
        else:
            st.markdown(
                f"""
                <div class="result">
                    <div class="result-label">Recommended Routine Type</div>
                    <h2>Your {data["recommended_category"]} ritual</h2>
                    <div>{data["profile_summary"]}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            tab_products, tab_morning, tab_night, tab_reasoning = st.tabs(
                ["Products", "Morning", "Night", "Why it fits"]
            )

            with tab_products:
                for product in data["product_matches"]:
                    product_visual = product_shot_html(product["category"], product["name"])
                    st.markdown(
                        f"""
                        <div class="product-card">
                            {product_visual}
                            <div>
                                <strong>{product["name"]}</strong>
                                <small>{product["category"]}</small>
                                <small>{product["reason"]}</small>
                            </div>
                            <a class="product-link" href="{product["product_url"]}" target="_blank">View product</a>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

            with tab_morning:
                st.markdown('<div class="panel"><div class="panel-title">Morning Routine</div>', unsafe_allow_html=True)
                render_steps(data["morning_routine"])
                st.markdown("</div>", unsafe_allow_html=True)

            with tab_night:
                st.markdown('<div class="panel"><div class="panel-title">Night Routine</div>', unsafe_allow_html=True)
                render_steps(data["night_routine"])
                st.markdown("</div>", unsafe_allow_html=True)

            with tab_reasoning:
                st.markdown(f'<div class="reason">{data["explanation"]}</div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="footer">
        4Mation Skins routine finder prototype | Built by Sutikshan Pathania
    </div>
    </div>
    """,
    unsafe_allow_html=True,
)
