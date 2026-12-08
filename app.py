from flask import Flask, render_template_string, send_file
import qrcode
import io

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="si">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>චතුනි තේජානි 💗</title>
<style>
*{box-sizing:border-box}
body{
 margin:0; min-height:100vh; overflow-x:hidden;
 background:linear-gradient(135deg,#170d2d,#50153e,#170d2d);
 color:white;text-align:center;font-family:sans-serif;
}
video{
 position:fixed;inset:0;width:100%;height:100%;
 object-fit:cover;opacity:.23;z-index:-2;
}
body:after{
 content:"";position:fixed;inset:0;
 background:radial-gradient(circle,#ff4e9b22,transparent 70%);
 z-index:-1;pointer-events:none;
}
main{padding:35px 18px;max-width:650px;margin:auto}
h1{
 color:#ffb6d5;font-size:clamp(30px,8vw,48px);
 text-shadow:0 0 20px #ff3eaa;
 animation:glow 2s infinite alternate;
}
h2{color:#ffd1e6}
p{font-size:18px;line-height:2}
button{
 border:1px solid #ffb6d5;background:#e83e91;
 color:white;border-radius:30px;padding:14px 25px;
 font-size:17px;margin:12px;box-shadow:0 0 20px #ff4e9b66;
}
.card{
 background:#ffffff12;border:1px solid #ffffff35;
 border-radius:25px;padding:25px;margin:25px 0;
 backdrop-filter:blur(10px);
}
.heart{
 position:fixed;bottom:-50px;animation:float 8s linear infinite;
 pointer-events:none;z-index:5;
}
@keyframes float{
 to{transform:translateY(-115vh) rotate(360deg);opacity:0}
}
@keyframes glow{
 from{text-shadow:0 0 8px #ff4e9b}
 to{text-shadow:0 0 30px #ffb6d5,0 0 45px #ff4e9b}
}
#letter{display:none;animation:appear 2s}
@keyframes appear{from{opacity:0;transform:scale(.8)}
to{opacity:1;transform:scale(1)}}
</style>
</head>
<body>
<video autoplay muted loop playsinline>
 <source src="/static/intro.mp4" type="video/mp4">
</video>
<main>
<div style="font-size:55px">🌹🦋💗</div>
<h1>චතුනි තේජානි</h1>
<p>මේ පුංචි Surprise එක ඔයා වෙනුවෙන්මයි... 💕</p>

<div class="card">
<h2>🌸 මගේ ආදරණීය චතුනි 🌸</h2>
<p>ඔයාගේ ජීවිතයේ ලස්සනම හීන සැබෑ කරගන්න
ඔයාට ශක්තිය ධෛර්යය ලැබේවා!</p>
<p>O/L විභාගයට හදවතින්ම සුබ පැතුම්!</p>
<p>බය වෙන්න එපා. විශ්වාසයෙන් මුහුණ දෙන්න.
ඔයාට පුළුවන්! ❤️</p>
</div>

<button onclick="showBest()">පුංචි Surprise එක බලන්න 💗</button>

<div id="best" style="display:none">
<h1>ALL THE BEST</h1>
<h1>චූටි 💗</h1>
<div style="font-size:55px">💖🌹✨🦋</div>
<button onclick="showLetter()">LOVELY LETTER 💌</button>
</div>

<div id="letter" class="card">
<h2>💌 ආදරණීය චතුනි තේජානි 💗</h2>
<p>
ඔයාගේ ජීවිතයේ ලස්සනම ගමනක් වෙන
මේ O/L විභාගයට මගේ හදවතින්ම
සුබ පැතුම්!
<br><br>
ඔයා මහන්සි වෙලා ඉගෙනගත්ත හැම දෙයක්ම
මතක් කරගෙන විශ්වාසයෙන් විභාගයට මුහුණ දෙන්න.
<br><br>
ප්‍රතිඵලය මොකක් වුණත් ඔයාගේ වටිනාකම
ඒකෙන් තීරණය වෙන්නේ නැහැ.
ඔයාගේ හීන වෙනුවෙන් ඉදිරියටම යන්න.
<br><br>
හැමදාමත් සතුටින් හිනා වෙලා ඉන්න.
ඔයාට ලස්සන අනාගතයක් ලැබේවා! 🌸
<br><br>
<strong>ALL THE BEST චූටි! 💗</strong>
</p>
<div style="font-size:45px">🌹💗🦋</div>
</div>
</main>
<script>
function showBest(){
 document.getElementById('best').style.display='block';
 document.getElementById('best').scrollIntoView({behavior:'smooth'});
}
function showLetter(){
 document.getElementById('letter').style.display='block';
 document.getElementById('letter').scrollIntoView({behavior:'smooth'});
}
for(let i=0;i<18;i++){
 let h=document.createElement('div');
 h.className='heart';
 h.textContent=['💗','💕','🌸','✨','🦋'][i%5];
 h.style.left=Math.random()*100+'%';
 h.style.animationDelay=Math.random()*8+'s';
 h.style.fontSize=(18+Math.random()*25)+'px';
 document.body.appendChild(h);
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

@app.route("/qr")
def qr():
    img = qrcode.make("http://127.0.0.1:5000")
    data = io.BytesIO()
    img.save(data, format="PNG")
    data.seek(0)
    return send_file(data, mimetype="image/png")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
