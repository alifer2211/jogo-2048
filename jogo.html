<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>2048 em JavaScript</title>
  <style>
    body { font-family: Arial, sans-serif; text-align: center; background: #000; color: white; }
    #game { display: grid; grid-template-columns: repeat(4, 100px); gap: 10px; margin: 20px auto; width: max-content; }
    .cell { width: 100px; height: 100px; display: flex; align-items: center; justify-content: center;
            font-size: 25px; font-weight: bold; border-radius: 5px; }
    #overlay {
      position: fixed; top: 0; left: 0; width: 100%; height: 100%;
      background: rgba(0,0,0,0.9); display: none; flex-direction: column;
      align-items: center; justify-content: center; color: blue;
    }
    #overlay h1 { font-size: 40px; margin-bottom: 20px; }
    #overlay button { font-size: 20px; padding: 10px 20px; }
  </style>
</head>
<body>
  <h1>2048</h1>
  <div id="score">Pontuação: 0</div>
  <div id="recorde">Recorde: 0</div>
  <div id="game"></div>

  <div id="overlay">
    <h1>SE FUDEU!</h1>
    <button onclick="restartGame()">Tentar novamente</button>
  </div>

  <script>
    const SIZE = 4;
    let board, score, recorde = 0;

    const COLORS = {
      0: ["#808080", "#000000"],
      2: ["#ADD8E6", "#000000"],
      4: ["#ede0c8", "#000000"],
      8: ["#f2b179", "#f9f6f2"],
      16: ["#f59563", "#f9f6f2"],
      32: ["#f67c5f", "#f9f6f2"],
      64: ["#f65e3b", "#f9f6f2"],
      128: ["#edcf72", "#f9f6f2"],
      256: ["#edcc61", "#f9f6f2"],
      512: ["#edc850", "#f9f6f2"],
      1024: ["#edc53f", "#f9f6f2"],
      2048: ["#edc22e", "#f9f6f2"]
    };

    function initBoard() {
      board = Array.from({length: SIZE}, () => Array(SIZE).fill(0));
      score = 0;
      const gameDiv = document.getElementById("game");
      gameDiv.innerHTML = "";
      for (let i = 0; i < SIZE; i++) {
        for (let j = 0; j < SIZE; j++) {
          const cell = document.createElement("div");
          cell.className = "cell";
          cell.id = `cell-${i}-${j}`;
          gameDiv.appendChild(cell);
        }
      }
      addNumber(); addNumber();
      updateBoard();
    }

    function addNumber() {
      let empty = [];
      for (let i = 0; i < SIZE; i++) {
        for (let j = 0; j < SIZE; j++) {
          if (board[i][j] === 0) empty.push([i, j]);
        }
      }
      if (empty.length > 0) {
        let [i, j] = empty[Math.floor(Math.random() * empty.length)];
        board[i][j] = Math.random() < 0.9 ? 2 : 4;
      }
    }

    function updateBoard() {
      for (let i = 0; i < SIZE; i++) {
        for (let j = 0; j < SIZE; j++) {
          const val = board[i][j];
          const cell = document.getElementById(`cell-${i}-${j}`);
          cell.textContent = val === 0 ? "" : val;
          const [bg, fg] = COLORS[val] || ["#3c3a32", "#f9f6f2"];
          cell.style.background = bg;
          cell.style.color = fg;
        }
      }
      document.getElementById("score").textContent = "Pontuação: " + score;
      document.getElementById("recorde").textContent = "Recorde: " + recorde;
    }

    function compress(line) {
      line = line.filter(x => x !== 0);
      for (let i = 0; i < line.length - 1; i++) {
        if (line[i] === line[i+1]) {
          line[i] *= 2;
          score += line[i];
          line.splice(i+1, 1);
        }
      }
      while (line.length < SIZE) line.push(0);
      return line;
    }

    function move(direction) {
      let newBoard;
      if (direction === "left") {
        newBoard = board.map(row => compress(row));
      } else if (direction === "right") {
        newBoard = board.map(row => compress(row.reverse()).reverse());
      } else if (direction === "up") {
        newBoard = transpose(board).map(row => compress(row));
        newBoard = transpose(newBoard);
      } else if (direction === "down") {
        newBoard = transpose(board).map(row => compress(row.reverse()).reverse());
        newBoard = transpose(newBoard);
      }
      if (JSON.stringify(newBoard) !== JSON.stringify(board)) {
        board = newBoard;
        addNumber();
        updateBoard();
        if (!canMove()) gameOver();
      }
    }

    function transpose(matrix) {
      return matrix[0].map((_, i) => matrix.map(row => row[i]));
    }

    function canMove() {
      for (let i = 0; i < SIZE; i++) {
        for (let j = 0; j < SIZE; j++) {
          if (board[i][j] === 0) return true;
          if (j < SIZE-1 && board[i][j] === board[i][j+1]) return true;
          if (i < SIZE-1 && board[i][j] === board[i+1][j]) return true;
        }
      }
      return false;
    }

    function gameOver() {
      if (score > recorde) recorde = score;
      document.getElementById("overlay").style.display = "flex";
      setTimeout(restartGame, 10000); // reinicia sozinho em 10s
    }

    function restartGame() {
      document.getElementById("overlay").style.display = "none";
      initBoard();
    }

    document.addEventListener("keydown", e => {
      if (e.key === "ArrowLeft") move("left");
      if (e.key === "ArrowRight") move("right");
      if (e.key === "ArrowUp") move("up");
      if (e.key === "ArrowDown") move("down");
    });

    initBoard();
  </script>
</body>
</html>

