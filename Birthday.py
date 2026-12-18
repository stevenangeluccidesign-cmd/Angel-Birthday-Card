from pathlib import Path
import webbrowser

html = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>Happy Birthday Angel!</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    min-height: 100vh;
    min-height: 100dvh;
    display: flex;
    justify-content: center;
    align-items: center;
    text-align: center;
    font-family: Georgia, serif;
    color: white;
    background: radial-gradient(circle, #387b79, #102b35);
    padding: 20px;
}

#envelope {
    cursor: pointer;
    background: transparent;
    border: none;
    color: white;
    font-family: Georgia, serif;
    width: 100%;
}

.mail {
    font-size: clamp(100px, 30vw, 180px);
    display: block;
    animation: float 2s infinite ease-in-out;
}

@keyframes float {
    50% {
        transform: translateY(-15px);
    }
}

#card {
    display: none;
    width: 100%;
    max-width: 460px;
    padding: 35px 22px;
    background: #fff5df;
    color: #174b48;
    border: 6px double #c49a39;
    border-radius: 22px;
    box-shadow: 0 15px 50px #0006;
    animation: openCard 0.8s ease;
}

@keyframes openCard {
    from {
        transform: scale(0.4) rotate(-8deg);
        opacity: 0;
    }
    to {
        transform: scale(1) rotate(0);
        opacity: 1;
    }
}

h1 {
    color: #bd4554;
    font-size: clamp(34px, 9vw, 52px);
    margin: 14px 0;
}

p {
    font-size: 20px;
    line-height: 1.6;
}

.decorations {
    font-size: 38px;
}

.signature {
    font-style: italic;
    font-size: 28px;
    margin-top: 24px;
}

.confetti {
    position: fixed;
    top: -20px;
    width: 9px;
    height: 15px;
    pointer-events: none;
    animation: fall 4s linear forwards;
}

@keyframes fall {
    to {
        transform: translateY(110vh) rotate(720deg);
    }
}

.close {
    margin-top: 20px;
    padding: 10px 20px;
    border: 1px solid #174b48;
    border-radius: 20px;
    background: transparent;
    color: #174b48;
    cursor: pointer;
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation: none !important;
    }
}
</style>
</head>

<body>

<button id="envelope" onclick="openCard()">
    <h2>A Special Delivery for Angel</h2>
    <span class="mail">💌</span>
    <h3>Tap to Open</h3>
</button>

<div id="card">

    <div class="decorations">🎈🎂🎈</div>

    <h1>Happy Birthday<br>Angel!</h1>

    <p>
        Wishing you a wonderful birthday filled with
        happiness, laughter, and beautiful memories.
    </p>

    <p>
        May the year ahead bring you good health,
        happiness, and countless reasons to smile.
    </p>

    <h2>Enjoy your special day!</h2>

    <div class="signature">— Steven</div>

    <div class="decorations">🌷🌹🌷</div>

    <button class="close" onclick="closeCard()">
        Close Card
    </button>

</div>

<script>
function openCard() {
    document.getElementById("envelope").style.display = "none";
    document.getElementById("card").style.display = "block";

    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
        return;
    }

    const colors = [
        "#FFD700",
        "#FF69B4",
        "#FF5252",
        "#40E0D0",
        "#A66CFF",
        "#FFA500"
    ];

    for (let i = 0; i < 100; i++) {
        const piece = document.createElement("div");

        piece.className = "confetti";
        piece.style.left = Math.random() * 100 + "vw";
        piece.style.background =
            colors[Math.floor(Math.random() * colors.length)];

        piece.style.animationDelay = Math.random() * 2 + "s";

        document.body.appendChild(piece);

        setTimeout(() => piece.remove(), 6500);
    }
}

function closeCard() {
    document.getElementById("card").style.display = "none";
    document.getElementById("envelope").style.display = "block";
}
</script>

</body>
</html>
"""

# Save Angel.html beside Birthday.py
file = Path(__file__).resolve().with_name("Angel.html")

file.write_text(html, encoding="utf-8")

print("Birthday card created!")
print("Your card is saved here:")
print(file)

webbrowser.open(file.as_uri())