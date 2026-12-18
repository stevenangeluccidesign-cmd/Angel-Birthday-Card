import webbrowser
from pathlib import Path

html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
body {
    background: radial-gradient(circle, #315b68, #102127);
    min-height: 100vh;
    margin: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    text-align: center;
    font-family: Georgia, serif;
    color: white;
}

#envelope {
    cursor: pointer;
    animation: float 2s infinite ease-in-out;
}

@keyframes float {
    50% {transform: translateY(-15px);}
}

#card {
    display: none;
    background: #fff8e8;
    color: #174b48;
    padding: 30px;
    width: 75%;
    max-width: 420px;
    border: 6px double goldenrod;
    border-radius: 20px;
    box-shadow: 0 15px 50px #0008;
    animation: openCard 1s ease;
}

@keyframes openCard {
    from {
        transform: scale(0.2) rotate(-10deg);
        opacity: 0;
    }
    to {
        transform: scale(1);
        opacity: 1;
    }
}

h1 {
    color: #c64b55;
    font-size: 42px;
}

p {
    font-size: 20px;
    line-height: 1.6;
}

.confetti {
    position: fixed;
    top: -30px;
    pointer-events: none;
    animation: fall 4s linear forwards;
}

@keyframes fall {
    to {
        transform: translateY(110vh) rotate(720deg);
    }
}
</style>
</head>

<body>

<div id="envelope" onclick="openCard()">
    <h2>A Special Delivery for Angel</h2>
    <div style="font-size:150px">💌</div>
    <h3>Tap to Open</h3>
</div>

<div id="card">
    <div style="font-size:45px">🎈🎂🎈</div>

    <h1>Happy Birthday<br>Angel!</h1>

    <p>
    Wishing you a wonderful birthday
    filled with happiness, laughter,
    and everything that makes you smile.
    </p>

    <p>
    May the year ahead bring you
    good health, success, and
    countless beautiful memories.
    </p>

    <h2>Enjoy your special day!</h2>

    <h2>— Steven</h2>

    <div style="font-size:35px">🌷🌹🌷</div>
</div>

<script>
function openCard() {
    document.getElementById("envelope").style.display = "none";
    document.getElementById("card").style.display = "block";

    const colors = [
        "gold", "pink", "red",
        "cyan", "lime", "orange"
    ];

    for (let i = 0; i < 120; i++) {
        let piece = document.createElement("div");

        piece.className = "confetti";
        piece.style.left = Math.random() * 100 + "vw";
        piece.style.background =
            colors[Math.floor(Math.random() * colors.length)];

        piece.style.width = "9px";
        piece.style.height = "16px";
        piece.style.animationDelay = Math.random() * 3 + "s";

        document.body.appendChild(piece);

        setTimeout(() => piece.remove(), 7500);
    }
}
</script>

</body>
</html>
"""

file = Path("Angel.html").resolve()
file.write_text(html, encoding="utf-8")

webbrowser.open(file.as_uri())

print("Birthday card created!")