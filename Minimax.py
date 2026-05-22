from flask import Flask

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Cờ Caro 3x3</title>

<style>

body{
background:#111;
color:white;
font-family:Arial;
text-align:center;
}

h1{
margin-top:30px;
}

.board{

display:grid;

grid-template-columns:repeat(3,120px);

gap:8px;

justify-content:center;

margin-top:30px;

}

.cell{

width:120px;

height:120px;

background:white;

color:black;

font-size:60px;

display:flex;

align-items:center;

justify-content:center;

cursor:pointer;

border-radius:10px;

}

.cell:hover{
background:#ddd;
}

button{

padding:10px 20px;

margin-top:20px;

font-size:18px;

}

</style>

</head>

<body>

<h1>🎮 Cờ Caro 3x3</h1>

<h2 id="status">Bạn: X</h2>

<div class="board" id="board"></div>

<button onclick="resetGame()">
Chơi lại
</button>

<script>

let board=["","","","","","","","",""]

let gameOver=false

const boardDiv=document.getElementById("board")

const status=document.getElementById("status")

const cells=[]

for(let i=0;i<9;i++){

let c=document.createElement("div")

c.className="cell"

c.onclick=()=>playerMove(i)

boardDiv.appendChild(c)

cells.push(c)

}

function draw(){

for(let i=0;i<9;i++){

cells[i].innerText=board[i]

}

}

function playerMove(i){

if(gameOver)return

if(board[i]!="")return

board[i]="X"

draw()

if(win("X")){

status.innerHTML="🏆 Bạn thắng!"

gameOver=true

return

}

if(full()){

status.innerHTML="🤝 Hòa!"

return

}

setTimeout(aiMove,300)

}

function aiMove(){

let empty=[]

for(let i=0;i<9;i++){

if(board[i]=="")

empty.push(i)

}

let move=empty[
Math.floor(
Math.random()*empty.length
)
]

board[move]="O"

draw()

if(win("O")){

status.innerHTML="🤖 Máy thắng!"

gameOver=true

return

}

if(full()){

status.innerHTML="🤝 Hòa!"

}

}

function win(p){

let w=[

[0,1,2],
[3,4,5],
[6,7,8],

[0,3,6],
[1,4,7],
[2,5,8],

[0,4,8],
[2,4,6]

]

for(let a of w){

if(
a.every(
x=>board[x]==p
)
)
return true

}

return false

}

function full(){

return !board.includes("")

}

function resetGame(){

board=["","","","","","","","",""]

gameOver=false

status.innerHTML="Bạn: X"

draw()

}

draw()

</script>

</body>

</html>
"""


@app.route("/")
def home():
    return HTML


if __name__ == "__main__":
    app.run(debug=True)