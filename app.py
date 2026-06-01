import streamlit as st

st.set_page_config(
    page_title="Trump $250 Bill – Spinning with Balloons & Stars",
    page_icon="🎈",
    layout="centered"
)

# Custom CSS for spinning, balloons, and stars
st.markdown("""
<style>
    body {
        overflow: hidden;
    }
    .stApp {
        background: linear-gradient(135deg, #0a2f6c, #03152e);
        min-height: 100vh;
    }
    /* Spinning bill container */
    .bill-container {
        display: flex;
        justify-content: center;
        align-items: center;
        margin: 50px auto;
        perspective: 800px;
    }
    .spinning-bill {
        width: 400px;
        animation: spin 6s linear infinite;
        border-radius: 20px;
        box-shadow: 0 0 30px rgba(255,215,0,0.8);
        transition: transform 0.3s;
    }
    .spinning-bill:hover {
        animation: spin 3s linear infinite;
        transform: scale(1.05);
    }
    @keyframes spin {
        0% { transform: rotateY(0deg); }
        100% { transform: rotateY(360deg); }
    }
    /* Balloons floating */
    .balloon {
        position: fixed;
        bottom: -100px;
        font-size: 50px;
        opacity: 0.8;
        animation: floatUp 8s linear infinite;
        z-index: 999;
    }
    @keyframes floatUp {
        0% { bottom: -100px; opacity: 0; transform: translateX(0); }
        10% { opacity: 1; }
        90% { opacity: 1; }
        100% { bottom: 110%; opacity: 0; transform: translateX(40px); }
    }
    /* Stars twinkling */
    .star {
        position: fixed;
        color: gold;
        font-size: 20px;
        animation: twinkle 2s ease-in-out infinite;
        z-index: 998;
    }
    @keyframes twinkle {
        0%, 100% { opacity: 0.2; text-shadow: 0 0 5px gold; }
        50% { opacity: 1; text-shadow: 0 0 20px gold; }
    }
</style>
""", unsafe_allow_html=True)

# Generate random balloons and stars using JavaScript injected via HTML
# But we can also create them with pure CSS using multiple divs. Simpler: use JS to add random elements.
html_js = """
<div id="balloon-container"></div>
<div id="star-container"></div>

<script>
    const balloonEmojis = ['🎈', '🎈', '🎈', '🎈', '🎈', '🎈', '🎈', '🎈', '🎈', '🎈'];
    const starEmojis = ['⭐', '🌟', '✨', '⭐', '🌟', '✨', '⭐', '🌟', '✨'];

    function createBalloon() {
        const balloon = document.createElement('div');
        balloon.className = 'balloon';
        balloon.style.left = Math.random() * 100 + '%';
        balloon.style.animationDuration = 5 + Math.random() * 8 + 's';
        balloon.style.fontSize = 30 + Math.random() * 40 + 'px';
        balloon.textContent = balloonEmojis[Math.floor(Math.random() * balloonEmojis.length)];
        document.getElementById('balloon-container').appendChild(balloon);
        setTimeout(() => { balloon.remove(); }, 12000);
    }

    function createStar() {
        const star = document.createElement('div');
        star.className = 'star';
        star.style.left = Math.random() * 100 + '%';
        star.style.top = Math.random() * 100 + '%';
        star.style.fontSize = 15 + Math.random() * 25 + 'px';
        star.textContent = starEmojis[Math.floor(Math.random() * starEmojis.length)];
        document.getElementById('star-container').appendChild(star);
        setTimeout(() => { star.remove(); }, 2000);
    }

    setInterval(createBalloon, 800);
    setInterval(createStar, 300);
</script>
"""

st.components.v1.html(html_js, height=0)

# Main content
st.markdown("""
<div style="text-align: center; margin-top: 20px;">
    <h1 style="color: #ffd966;">🇺🇸 Trump $250 Bill 🇺🇸</h1>
    <p style="color: white; font-size: 1.2rem;">Watch it spin with balloons and stars!</p>
</div>
""", unsafe_allow_html=True)

# Image of the bill (replace with your actual image link)
# Placeholder image – replace the URL below with your final picture link
bill_image_url = "https://raw.githubusercontent.com/Deslandes1/trump-bill/main/trump250.jpg"  # <-- CHANGE THIS TO YOUR ACTUAL IMAGE LINK

st.markdown(f"""
<div class="bill-container">
    <img src="{bill_image_url}" class="spinning-bill" alt="Trump $250 Bill">
</div>
""", unsafe_allow_html=True)

st.caption("✨ Spinning effect + flying balloons and twinkling stars ✨")
