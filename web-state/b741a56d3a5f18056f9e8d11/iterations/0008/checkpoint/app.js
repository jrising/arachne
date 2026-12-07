document.getElementById('startButton').addEventListener('click', function() {
  const playerName = document.getElementById('playerName').value || 'Adventurer';
  document.getElementById('greeting').textContent = 'Welcome, ' + playerName + '!';
  document.getElementById('portal').style.boxShadow = '0 0 20px #0f0';
  const monster = document.getElementById('monster');
  monster.style.display = 'inline-block';
  console.log('Adventure started for ' + playerName);
});

document.addEventListener('mousemove', function(event) {
  const monster = document.getElementById('monster');
  if (monster.style.display === 'inline-block') {
    const gameArea = document.getElementById('gameArea').getBoundingClientRect();
    const monsterWidth = monster.offsetWidth;
    const monsterHeight = monster.offsetHeight;
    const mouseX = event.clientX - gameArea.left - monsterWidth / 2;
    const mouseY = event.clientY - gameArea.top - monsterHeight / 2;
    const boundedX = Math.max(0, Math.min(mouseX, gameArea.width - monsterWidth));
    const boundedY = Math.max(0, Math.min(mouseY, gameArea.height - monsterHeight));
    monster.style.left = boundedX + 'px';
    monster.style.top = boundedY + 'px';
  }
});
